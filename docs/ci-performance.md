# Performances CI/CD

Ce document décrit comment la CI de Project S est optimisée, avec les mesures qui
justifient chaque choix, ce qui a été écarté et pourquoi, et comment suivre les
performances dans le temps. Toutes les mesures viennent de runners GitHub
standards (`ubuntu-22.04` : 4 vCPU / 16 Go ; `windows-latest` : 4 vCPU / 16 Go),
mesurées le 2026-12-01. Sauf mention contraire, une mesure de benchmark est un
seul échantillon par variante : les écarts de moins de ±15 % ne sont pas
considérés comme significatifs.

## Principes

1. **Optimiser le processus, jamais le produit.** Les profils `release` des
   dépôts (LTO, `codegen-units = 1`, `debug = "line-tables-only"`) ne changent
   pas : le binaire livré est identique.
2. **Aucune vérification supprimée ou déplacée vers un nightly.** Les mêmes
   commandes tournent sur chaque PR : fmt, clippy `-D warnings`, rustdoc,
   frontières, cargo-deny (advisories, bans, licences, sources), tests Linux et
   Windows, `--check` du binaire livré.
3. **Mesurer avant de garder.** Une optimisation sans gain mesuré est retirée,
   même si elle est réputée rapide (mold, nextest).

## Où passait le temps (avant, médianes des 60 dernières exécutions)

| dépôt | CI / PR (médiane) | max | job critique |
|---|---|---|---|
| Project-s | 389 s | 702 s | test Linux 385 s |
| Project-s-engine | 434 s | 1321 s | test Windows (jusqu'à 1009 s) |
| Project-s-simulation | 146 s | 183 s | test Windows 144 s |
| Project-s-server | 71 s | 134 s | test Windows 68 s |
| Project-s-netcode / protocol / content | 49–60 s | 90 s | test Windows |

Dans le job `test (ubuntu-22.04)` de Project-s, avec le cache chaud :

| étape | durée |
|---|---|
| restauration du cache | 34 s |
| apt (bibliothèques Bevy) | 16 s |
| `cargo test --release` : compilation de `ps-client` (test) | 69 s |
| exécution des 58 tests | **4 s** |
| `cargo run --release -p ps-client -- --check` : **deuxième** compilation de `ps-client` | **188 s** |

Constats :

- **Les tests ne coûtent rien, la compilation coûte tout.** Dans tous les dépôts,
  l'exécution des tests dure de 1,5 à 4 s.
- **`--release` = LTO + `codegen-units = 1` pour les tests.** `cargo test
  --release` applique le profil release complet aux binaires de test. Une crate
  comme `ps-client` est alors optimisée par un seul thread LLVM, puis liée avec
  thin LTO.
- **`ps-client` compilé deux fois de suite dans le même job.** Une fois avec
  `cfg(test)`, une fois pour le binaire.
- **Évictions de cache.** Project-s occupait 10,6 Gio de cache Actions pour une
  limite de 10 Gio. Chaque PR écrivait ses propres caches de 1 Gio, et chaque
  release (qui modifie `Cargo.lock`) en créait de nouveaux. Les dépôts peu actifs
  (engine) perdaient leur cache de `main` et repartaient à froid : 8 min sous
  Linux, 16 min sous Windows.
- **cargo-deny** reconstruisait un conteneur Docker à chaque exécution : 13 s de
  build, puis 30 s d'exécution.
- **Contenu testé ≠ contenu livré.** Le workflow testait Project-s-content
  `v0.1.0` par défaut, alors que Project-s épingle `v0.5.0` et Project-s-server
  `v0.3.0` dans `.content-version`.

## Ce qui a changé

### Profil de test (rust.yml)

Le job `test` compile en `--release` avec trois surcharges, passées par
variables d'environnement Cargo (aucun `Cargo.toml` modifié) :

```
CARGO_PROFILE_RELEASE_LTO=false
CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
CARGO_PROFILE_RELEASE_DEBUG=false
```

Ce qui ne change pas : `opt-level = 3`, les features, `debug-assertions` et
`overflow-checks` (désactivés comme en release), `panic = "unwind"`, la cible et
la sémantique flottante. rustc ne réassocie ni ne contracte jamais les opérations
flottantes, donc LTO et codegen-units ne modifient pas les résultats. Aucun test
non ignoré n'asserte une durée : les seuls tests chronométrés
(`bot_metrics`, `bot_match_report`) sont `#[ignore]`.

`test-release-profile: true` rétablit le profil release complet pour un dépôt
qui en aurait besoin.

Benchmark sur `ps-client` (Linux, recompilation après modification de `main.rs`) :

| | profil release | profil de test | gain |
|---|---|---|---|
| binaire de test | 76 s | 6,5 s | −91 % |
| binaire `--check` | 235 s | 20 s | −91 % |
| `target/` après build | 3,4 Go | 2,2 Go | −35 % |

### `release-check` : le binaire livré, en parallèle

La vérification `--check` du binaire livré passe dans un job séparé,
`release-check`. Il utilise le **profil release intact**, comme avant. Ce job
tourne en parallèle des tests au lieu de s'exécuter après eux, et le binaire de
test n'est plus recompilé deux fois dans le même job. Son cache Cargo
(`shared-key: release-check`) est relu par le build Linux des workflows de
release, qui repartent donc des dépendances déjà compilées sur `main`.

### Windows : rust-lld pour les binaires de test

Les runners `windows-latest` tombent sur au moins trois générations de
processeurs (AMD EPYC 9V45, 9V74 et 7763). Pour le même build à froid, l'écart
va de 647 s à 1170 s, soit un facteur 1,8. Comparer deux variantes mesurées
sur deux runners différents n'a donc **aucune valeur** : les mesures ci-dessous
sont des A/B réalisés dans un même job, donc sur le même processeur.

| A/B dans un même job (`ps-client`, profil de test) | référence | variante | écart |
|---|---|---|---|
| Dev Drive, EPYC 9V45 : à froid / binaire | 647 s / 23,1 s | 643 s / 24,6 s | bruit |
| Dev Drive, EPYC 9V74, ordre inversé : à froid / binaire | 823 s / 31,8 s | 841 s / 31,7 s | bruit |
| rust-lld, EPYC 7763 : à froid | 1170 s | 1118 s | −4 % |
| rust-lld, EPYC 7763 : recompilation du binaire | 41,1 s | 38,0 s | −8 % |
| rust-lld, EPYC 7763 : recompilation des tests | 14,0 s | 11,4 s | −18 % |

rust-lld lie donc les binaires de test Windows de la CI. Les binaires
**livrés** (workflows de release) restent liés par link.exe : leur compatibilité
est établie et l'outillage de diagnostic (PDB) reste le même.

### Caches

- Écrits **uniquement depuis la branche par défaut** (`save-if`). Une PR lit le
  cache de `main` mais ne l'écrit pas : plus de doublon de 1 Gio par PR ni
  d'éviction du cache de `main`. C'est aussi une protection : une PR externe ne
  peut pas empoisonner un cache utilisé ensuite par `main` ou par une release.
- `debug = false` dans le profil de test divise par deux la taille de `target/`
  (2,2 Go au lieu de 4,2 Go avec les tables de lignes, pour un temps à peu près
  égal).

### Autres

- cargo-deny 0.22.2 (même version que l'action) installé en binaire officiel,
  vérifié par SHA-256, avec les mêmes arguments `--all-features check
  advisories bans licenses sources` : 52 s → 21 s.
- `boundaries` sur `ubuntu-24.04`, qui embarque Python 3.12 (`tomllib`) : plus
  besoin de `setup-python`. Checkout clairsemé de `tools/`.
- `cargo fmt --check` en première étape du lint : un problème de format échoue
  en 10 s.
- Contenu à la version de `.content-version` du dépôt (sinon `v0.1.0`) : la CI
  teste le contenu qui est réellement livré.
- Annulation des exécutions obsolètes limitée aux PR : chaque commit de `main`
  est validé jusqu'au bout et écrit son cache.
- Toutes les actions sont épinglées par SHA, en gardant la version majeure déjà
  utilisée. Dependabot (`github-actions`) met à jour les SHA.

### Releases

- Plus de job `create` qui servait de barrière : les builds Linux et Windows
  démarrent immédiatement. Chacun crée la pré-release après un build réussi ;
  celui qui perd la course retrouve la release créée par l'autre. Effet de bord
  utile : un build qui échoue ne laisse plus de pré-release vide.
- `package.py` : `pigz -9`, même format gzip et même niveau que `tarfile`, sur
  tous les cœurs. L'archive Linux du client fait 101 Mo, car le binaire contient
  ses tables de lignes ; elle prenait 49 s en gzip mono-cœur. Contenu de
  l'archive vérifié identique (noms, modes, propriétaires, SHA-256 de chaque
  fichier).

### Docker (Project-s-server)

- Couche de dépendances séparée avec cargo-chef (binaire officiel épinglé par
  SHA-256) : modifier `crates/` ne recompile plus les dépendances.
- buildx avec cache de couches GitHub Actions : écrit depuis `main` seulement,
  relu par les PR et par le job `image` de la release.
- Contexte de build en liste blanche (`.dockerignore`) : une modification de la
  documentation, de la CI ou des outils laisse toutes les couches en cache.
- Image identique : même base, même profil release, mêmes fichiers, même
  utilisateur, même healthcheck. Le healthcheck de la CI est inchangé.

## Résultats (2026-12-01, runners GitHub standards)

« Avant » : médiane des PR réelles des 60 dernières exécutions, cache chaud
pour l'essentiel. « Après » : PR de migration, exécution relancée avec le cache
chaud (même commit, mêmes runners qu'en production). « Froid » : première
exécution sans aucun cache. Minutes : somme des jobs arrondis à la minute,
Windows comptés ×2 (équivalent facturable d'un dépôt privé ; les dépôts publics
ne paient rien).

| dépôt | PR avant | PR après, cache chaud | gain | après, à froid | minutes avant → après |
|---|---|---|---|---|---|
| Project-s | 389 s | **299 s** | −23 % | 993 s | 20 → 15 |
| Project-s-engine | 434 s (max 1321 s) | **118 s** | −73 % | 773 s | 24 → 8 |
| Project-s-simulation | 146 s | **81 s** | −45 % | 127 s | 11 → 8 |
| Project-s-protocol | 60 s | **42 s** | −30 % | 64 s | 6 → 6 |
| Project-s-netcode | 54 s | **40 s** | −26 % | 46 s | 6 → 6 |
| Project-s-server (CI) | 71 s | 71 s | ≈ | 178 s | 8 → 7 |
| Project-s-server (Docker) | 82 s | **35 s** | −57 % | 104 s | 2 → 2 |
| Project-s-content | 49 s | 45 s | ≈ | 97 s | 6 → 6 |

Détail des jobs qui portaient le chemin critique :

| job | avant | après |
|---|---|---|
| Project-s, test Linux | 385 s | **56 s** (compilation 7 s, tests 3 s) |
| Project-s, test Windows | 247 s | **141 s** |
| Project-s, vérification du binaire livré | 188–235 s (à la suite des tests) | 291 s (`release-check`, en parallèle) |
| Project-s-engine, test Linux | 248–337 s | **48 s** |
| Project-s-engine, test Windows | 430–1009 s | **111 s** |
| cargo-deny (tous les dépôts) | 30–52 s | **12–23 s** |
| package Linux du client (release) | 49 s | **14 s** |

Taille des caches : le cache de test Linux de Project-s passe de 1003 Mio à
570 Mio (−43 %). Les PR n'écrivent plus de cache, ce qui retire environ 2 Gio
de doublons dans Project-s.

Tests : **aucun changement dans les tests exécutés**. Pour chaque dépôt et
chaque OS, les mêmes tests (comparés par nom) passent, échouent ou sont
ignorés, avant et après : Project-s 58/59, engine 20, simulation 88 (+2
ignorés), protocol 18, content 20, netcode 8, server 4.

### Pourquoi Project-s ne gagne « que » 23 %

Son chemin critique est maintenant `release-check` (≈290 s). Ce job compile le
binaire **livré** avec le profil release du dépôt : thin LTO et
`codegen-units = 1`, c'est-à-dire un seul thread LLVM pour toute la crate
`ps-client`, qu'aucun cache ne peut sauter puisque c'est le code modifié. Pour
descendre en dessous, il faudrait :

- ne plus vérifier le binaire LTO sur chaque PR, mais seulement sur `main`.
  Exclu : cela retirerait une vérification de la PR ;
- changer le profil release, par exemple `codegen-units = 16`. Exclu : le code
  machine livré changerait. Le dépôt simulation a mesuré +12 % sur un tick
  sans ce profil ;
- utiliser un runner plus puissant (voir Limitations).

Sans `release-check`, la PR Project-s serait à 141 s.

### Variabilité des runners

Le même travail varie d'un facteur 1,8 selon le processeur du runner Windows
(EPYC 9V45, 9V74 ou 7763), et de ±20 % sous Linux. Les chiffres « après »
viennent d'un seul échantillon par dépôt. Le suivi hebdomadaire (médiane sur
14 jours) donnera des valeurs plus robustes.

## Limitations restantes (hors périmètre sans validation)

- **Runners plus gros** (GitHub Larger Runners, payants) : le chemin critique
  de Project-s est mono-thread (LLVM avec `codegen-units = 1`), donc plus de
  cœurs n'y changent presque rien. Un processeur plus rapide, oui. Le gain
  estimé est faible pour le coût : non recommandé pour l'instant.
- **Cache partagé entre dépôts** : voir plus haut ; nécessite un stockage S3
  payant.
- **Rendre `rust / release-check` obligatoire** dans le ruleset de Project-s
  (action d'administration à faire à la main).

## Écarté (mesuré)

| piste | mesure | décision |
|---|---|---|
| mold (Linux) | recompilation du binaire 20,9 s contre 20,2 s avec rust-lld | rust-lld est déjà le linker par défaut sous Linux depuis Rust 1.90 : aucun gain |
| cargo-nextest | les tests durent 1,5 à 4 s par dépôt | rien à paralléliser ; installer l'outil coûterait plus que le gain |
| tables de lignes dans les tests | `target/` 4,2 Go contre 2,2 Go, temps +10 % | `debug = false` |
| `CARGO_BUILD_JOBS=3` | build à froid 543 s contre 622 s, sur deux runners différents | non concluant : l'écart entre processeurs de runners (×1,8 sous Windows) dépasse largement l'effet mesuré. Pas de saturation mémoire observée avec 4 jobs sur 16 Go |
| Dev Drive (Windows) | A/B sur le même processeur : écart dans le bruit (−1 % à +3 %) ; une jonction à la place de `target/` était en outre archivée comme un simple lien par rust-cache, ce qui annulait le cache | retiré. Le gain de −49 % mesuré au premier essai venait d'un runner plus rapide, pas de Dev Drive |
| rust-lld pour les binaires livrés | — | non : gain modeste, et changer le linker d'un binaire distribué demande une validation de compatibilité qui ne se justifie pas pour ce gain |
| sccache (backend GitHub Actions) | non retenu | voir « Cache partagé entre dépôts » |
| apt sans `apt-get update` | les listes apt du runner sont périmées : l'installation échoue et il faut quand même `update` | retiré |
| artefact de la CI réutilisé par la release | — | la CI ne produit pas le binaire Windows, et le build Linux de release relit déjà le cache de `release-check` |

## Cache partagé entre dépôts (étudié, non déployé)

Les dépôts compilent beaucoup de dépendances communes (Bevy pour client et
engine, glam/serde partout, crates de simulation dans server et client).

- **sccache + backend GitHub Actions** : le cache Actions est **propre à chaque
  dépôt**, donc aucun partage entre dépôts. Il n'apporterait qu'une granularité
  par crate, que rust-cache couvre déjà pour les dépendances (les crates du
  workspace changent à chaque PR). Il ajoute aussi des centaines de requêtes de
  cache par build, soumises aux limites de débit. Non retenu.
- **sccache + stockage S3 (R2, B2, S3)** : seule option qui partage réellement
  entre dépôts. Coût : stockage plus requêtes, de l'ordre de quelques €/mois pour
  5 à 10 Go. Prérequis de sécurité : un bucket en écriture **seulement** depuis
  `main` (OIDC, sans clé longue durée), en lecture pour les PR internes, aucun
  accès pour les PR de forks. Cela suppose une infrastructure externe payante :
  **non déployé sans validation**.
- **Runner dédié avec cache persistant** : le VPS de production n'a ni la marge
  (4 cœurs, 7 Go, serveur de jeu en service) ni l'isolation nécessaires.
  Écarté.

## Suivi

- Chaque job `test` écrit dans son résumé : état du cache, durée de
  compilation, durée des tests, nombre de tests réussis, échoués et ignorés,
  taille de `target/`. `release-check` y écrit sa durée.
- `tools/ci_metrics.py` et le workflow **Performances CI** (chaque lundi, ou à la
  demande) donnent, pour chaque dépôt : médiane et p90 par workflow et par job,
  étapes les plus lentes, temps d'attente, échecs, minutes et taille des caches.
  Une régression est signalée quand la médiane récente dépasse la référence de
  plus de 25 % **et** de plus de 60 s, avec au moins 3 exécutions de chaque
  côté. La médiane absorbe un cache froid isolé, les seuils absorbent la
  variance des runners.

## Pour un nouveau dépôt

```yaml
jobs:
  rust:
    uses: SforSkill/Project-s-docs/.github/workflows/rust.yml@v0.2.0
    with:
      tools-ref: v0.2.0
      bevy: true                  # si Bevy
      content: true               # si les tests lisent Project-s-content
      release-check: "cargo run --release --locked -p <bin> -- --check"  # si binaire livré
```

Toutes les optimisations ci-dessus s'appliquent sans autre configuration.
