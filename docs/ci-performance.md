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

### Windows : Dev Drive

`target/` est placé sur un Dev Drive (ReFS, Defender en mode performance), créé
au début du job et monté par jonction à l'emplacement de `./target`. Cargo et
rust-cache ne voient pas la différence.

| Windows, profil de test | disque standard | rust-lld | Dev Drive |
|---|---|---|---|
| build à froid (`ps-client`, tests) | 1274 s | 866 s | **655 s** (−49 %) |
| recompilation du binaire | 45 s | 30 s | **25 s** (−45 %) |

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

## Écarté (mesuré)

| piste | mesure | décision |
|---|---|---|
| mold (Linux) | recompilation du binaire 20,9 s contre 20,2 s avec rust-lld | rust-lld est déjà le linker par défaut sous Linux depuis Rust 1.90 : aucun gain |
| cargo-nextest | les tests durent 1,5 à 4 s par dépôt | rien à paralléliser ; installer l'outil coûterait plus que le gain |
| tables de lignes dans les tests | `target/` 4,2 Go contre 2,2 Go, temps +10 % | `debug = false` |
| `CARGO_BUILD_JOBS=3` | build à froid 543 s contre 622 s, un seul échantillon | dans la variance des runners, non retenu sans mesures répétées |
| rust-lld (Windows) | −32 % à froid, mais moins bon que Dev Drive | voir la ligne « Dev Drive + rust-lld » de la section Résultats |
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
