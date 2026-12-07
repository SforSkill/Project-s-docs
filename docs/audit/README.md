# Audit du 4 décembre 2026 : intelligence, replay et lineups

> **Remplacé par l'audit de complétude du 7 décembre 2026** :
> [../../audit/AUDIT_SUMMARY.md](../../audit/AUDIT_SUMMARY.md). Sa matrice
> (`requirements-matrix.csv`) y est reprise, sections revues (§2, §6, §23, §53).

Audit critique de l'implémentation des deux cahiers des charges « Ultimate
Analytics Engine, Statistical Intelligence & Personal Hub » (n° 1) et
« Advanced Intelligence, Replay & Smart Lineup Engine » (n° 2). Plan de
départ : [../planned/intelligence.md](../planned/intelligence.md).

Chaque chiffre ci-dessous vient d'une commande exécutée le 4/12/2026 sur
Windows 11 (poste de développement), sauf mention contraire.

## Périmètre réel et limites

| Limite | Effet |
|---|---|
| Le cahier **n° 1 est introuvable** : aucune transcription locale ne le contient, seul son titre est cité | ses 79 sections **ne sont pas auditées** ; seul le registre de métriques est vérifié (ci-dessous) |
| Statuts attribués **par section** (92 sections, 1 233 exigences) | une exigence hérite du statut de sa section ; la colonne `granularite` le dit. Une vérification exigence par exigence reste à faire |
| Aucun joueur humain, aucun match humain | aucun modèle calibré ; rien ne peut être `VALIDATED` au sens du cahier |
| Client `Project-s` : 48 fichiers modifiés non commités sur `fix/glb-facing` | non touché, non testé |
| `Project-s-content` local : 13 commits de retard, 8 fichiers modifiés | les tests `golden` d'analytics échouent **en local** (empreinte de contenu), pas en CI |
| PHP local sans `mbstring` | PHPUnit du site non exécuté ici |
| Non fait dans cette session | audit du site déployé au navigateur, E2E en jeu, staging, vidéos, comparaison avec cstonx.com |

## Matrice

- [sections.csv](sections.csv) : statut, confiance, preuve et écart de chaque section.
- [requirements-matrix.csv](requirements-matrix.csv) : 1 233 exigences atomiques
  (`AL-<section>-<n>`), générées par [matrix.py](matrix.py) depuis le cahier n° 2
  (non versionné) : `python docs/audit/matrix.py CAHIER.md [--check]`.

Sortie de `matrix.py` :

| Statut | Exigences | Part des applicables |
|---|---:|---:|
| TESTED | 229 | 20,0 % |
| EXPERIMENTAL | 27 | 2,4 % |
| IMPLEMENTED | 10 | 0,9 % |
| PARTIAL | 446 | 38,9 % |
| DATA_REQUIRED | 91 | 7,9 % |
| BLOCKED | 63 | 5,5 % |
| MISSING | 280 | 24,4 % |
| VALIDATED | 0 | 0 % |
| **Applicables** | **1 146** | |
| Consignes de méthode (hors calcul) | 87 | |

Taux d'implémentation 23,2 %, de test 20,0 %, de validation 0 %. Une
exigence `PARTIAL` ne compte pas comme implémentée ; les exigences bloquées
ou en attente de données restent au dénominateur.

| Domaine | Exigences | Implémentées | Testées | Validées | Bloquées | Données requises | Partielles | Manquantes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Replay & Retry (§2-6) | 64 | 13 | 13 | 0 | 0 | 0 | 50 | 1 |
| Laboratoire (§7-9) | 53 | 0 | 0 | 0 | 0 | 44 | 0 | 9 |
| Player DNA (§10-12) | 53 | 22 | 22 | 0 | 0 | 20 | 11 | 0 |
| Rôles (§13-15) | 36 | 27 | 0 | 0 | 0 | 0 | 0 | 9 |
| Skill Tree (§16-18) | 41 | 10 | 10 | 0 | 0 | 0 | 31 | 0 |
| Entraînement (§19-22) | 42 | 0 | 0 | 0 | 0 | 6 | 9 | 27 |
| Qualité des données (§23-25) | 33 | 8 | 8 | 0 | 0 | 0 | 25 | 0 |
| API et SDK (§26-27) | 26 | 0 | 0 | 0 | 26 | 0 | 0 | 0 |
| Simulateur et physique (§29-31) | 65 | 20 | 20 | 0 | 0 | 0 | 45 | 0 |
| Recherche de trajectoires (§32-36) | 93 | 66 | 66 | 0 | 0 | 0 | 27 | 0 |
| Repères (§37-43) | 108 | 44 | 44 | 0 | 0 | 0 | 44 | 20 |
| Robustesse (§44-47) | 40 | 17 | 7 | 0 | 0 | 9 | 0 | 14 |
| Vidéos 3D (§48-52) | 61 | 0 | 0 | 0 | 0 | 0 | 0 | 61 |
| Console et site vers jeu (§53-60) | 24 | 4 | 4 | 0 | 0 | 0 | 18 | 2 |
| Bibliothèque (§61-66) | 110 | 0 | 0 | 0 | 37 | 0 | 36 | 37 |
| Hub et intégration (§67-72) | 62 | 0 | 0 | 0 | 0 | 0 | 0 | 62 |
| Interface du simulateur (§73-75) | 43 | 0 | 0 | 0 | 0 | 0 | 43 | 0 |
| Architecture, performances, tests (§76-89) | 174 | 35 | 35 | 0 | 0 | 12 | 89 | 38 |
| Documentation (§90) | 18 | 0 | 0 | 0 | 0 | 0 | 18 | 0 |

## Tests exécutés

| Dépôt (branche) | Commande | Résultat |
|---|---|---|
| Project-s-server (`feat/training-commands`) | fmt, clippy `-D warnings`, `cargo test --workspace --all-features --release --locked`, `--check` | 10 passés (9 avant correctif + 1 de régression), 0 ignoré |
| Project-s-server (`fix/messages-after-refused-join`) | idem + CI GitHub | 5 passés ; CI verte (PR #11) |
| Project-s-simulation (`feat/training-protocol`) | fmt, clippy, `cargo test --workspace --release --locked` | 127 passés, 2 ignorés (diagnostics `bot_metrics`, `bot_match_report`, ignorés à juste titre) |
| Project-s-simulation (`fix/robustness-denominator`) | idem | tout passe, + 1 test de régression (PR #15) |
| Project-s-analytics (`feat/intelligence-output`) | fmt, clippy, tests | 32 passés, **3 échoués en local** (`golden_*`, `track_interpolation_error` : empreinte du contenu local) ; CI GitHub verte sur la même branche |
| Project-s-protocol, netcode, engine (`main`) | `cargo test --workspace --all-features --locked` | 18, 8 et 16 passés |
| Project-s-website (`feat/intelligence-whatif`) | `tsc --noEmit`, `vitest run` | typecheck OK, 64/64 |
| Project-s-website | `php artisan test` | **non exécuté** (`mbstring` absent en local) |
| Project-s-website | `npm run data:check` | échec en local : fichiers générés plus récents que le contenu local, en retard |
| Registre de métriques | `ps-analyze catalog` | 170 métriques : 82 `tested`, 11 `experimental`, 77 `planned`, 0 identifiant dupliqué |

## Anomalies trouvées

| # | Gravité | Anomalie | État |
|---|---|---|---|
| 1 | P0 | **Plantage distant du serveur dédié** : un `Join` refusé retire le client, mais un second `Join` du même lot atteignait `expect("client")` (`server.rs:465`). Reproduit par test. | **Corrigé** : [Project-s-server#11](https://github.com/SforSkill/Project-s-server/pull/11) (CI verte) et sur `feat/training-commands` |
| 2 | P1 | **Robustesse surestimée** : un essai Monte Carlo qui faisait quitter le sol (rebord) sortait du dénominateur sans trace. | **Corrigé** : [Project-s-simulation#15](https://github.com/SforSkill/Project-s-simulation/pull/15). Rebord → échec ; dans un mur → `invalid`, signalé |
| 3 | P1 | **Versions divergentes** : client sur simulation `v0.3.0` (sans `DetMath`), serveur `main` sur `v0.3.1`, analytics sur `v0.4.0`, simulation `main` en `GAME_PROTOCOL 2`. Les replays enregistrés par le client ne sont pas analysables d'une machine à l'autre. | Ouvert : étape 4 du [REPORT d'analytics](https://github.com/SforSkill/Project-s-analytics/blob/main/docs/REPORT.md) toujours à faire |
| 4 | P1 | **`GAME_PROTOCOL 2` publié sans le client** : un serveur en protocole 2 refusera tous les clients actuels (protocole 1). Les commandes `setpos`/`setang` n'existent pas côté client (0 occurrence). | Ouvert : client, serveur et release à coordonner |
| 5 | P1 | `COMPATIBILITY_MATRIX.md` s'arrête à la release 2026.11-alpha.1 ; la règle d'`AGENTS.md` (contrat modifié → matrice à jour) n'a pas été appliquée pour `GAME_PROTOCOL 2` | Ouvert |
| 6 | P1 | La PR Dependabot [Project-s-server#10](https://github.com/SforSkill/Project-s-server/pull/10) **rétrograde** la simulation de `v0.3.1` à `v0.3.0` et échoue en CI (`--locked`) | Ouvert : **ne pas fusionner** ; ordre des tags à vérifier |
| 7 | P2 | Branches `feat/intelligence-output` (analytics) et `feat/intelligence-whatif` (site) poussées, CI verte, **sans PR** : « Et si ? », rôles, exercices et qualité ne sont pas en production | Ouvert : à relire puis à proposer. La fusion du site déploie en production |
| 8 | P2 | Trading : un test s'appelle `trade_within_window_only` ; le cahier n° 1 demande des fenêtres dynamiques et la faisabilité du trade | À vérifier avec le cahier n° 1 |
| 9 | P2 | `tolerance_map` (analyse de sensibilité) n'a aucun test | Ouvert |
| 10 | P2 | Profil « Utility Specialist » absent (16 profils) ; aucun widget lineup (11 types) | Ouvert |
| 11 | P3 | Workflow « Game content » du site resté `in_progress` plus de 20 min sur `main` | À surveiller |

## Ce qui tient

- **Une seule physique** : le calculateur du site exécute `ps-lineup` en WebAssembly, et les tests comparent les lancers au moteur natif ; pas de simulateur parallèle.
- **Commandes d'entraînement côté serveur** : refus hors du mode `training`, slot imposé par la connexion, débit borné, refus jamais enregistrés dans le replay, replay reproduit au hash près (tests). Sur un serveur dédié, aucun client n'est hôte (`listen_host = false`) : aucun joueur ne peut basculer une partie en mode entraînement.
- **Registre de métriques honnête** : les 77 métriques prévues sont déclarées `planned`, et aucune n'est affichée comme calculée.
- **Branchement de replay** : déterministe, testé (seeking au hash près).

## Priorités proposées

1. Fusionner #11 (serveur) puis #15 (simulation) ; fermer ou corriger Dependabot #10.
2. Client sur la simulation courante, avec `ClientMsg::Training` (console `setpos`/`setang`/`setstance`/`getpos`), puis release coordonnée client + serveur en protocole 2, et `COMPATIBILITY_MATRIX.md` à jour.
3. Relire puis proposer `feat/intelligence-output` et `feat/intelligence-whatif`.
4. Retrouver le cahier n° 1 et auditer ses 79 sections avec la même méthode (`sections.csv` + `matrix.py`).
5. Ensuite : vidéos (§48-52), bibliothèque de lineups sur les comptes Steam du site (§61), widgets et profil Utility Specialist (§67-68).
