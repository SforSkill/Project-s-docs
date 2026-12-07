# Doublons et mutualisation (07/12/2026)

Recherche : composants, formules, moteurs physiques, viewers, registres, API,
bases et documents qui font la même chose à deux endroits. Aucun code n'est
modifié pendant cette phase : chaque doublon a une tâche dans
`IMPLEMENTATION_BACKLOG.json`.

## Doublons confirmés (7)

| # | Doublon | Où | Risque | Stratégie | Tâche |
|---|---|---|---|---|---|
| DUP-1 | **Moteur de dégâts parallèle** : `resources/js/lib/ballistics.ts` est un portage TypeScript de `ps-weapons/src/damage.rs` (« Keep in step with that file ») | Project-s-website / Project-s-simulation | le calculateur de wallbang diverge dès que les dégâts changent ; aucun test de parité | exposer `damage.rs` dans `ps-lineup-wasm` (déjà chargé par le site) et supprimer le portage | X-P1-04 |
| DUP-2 | **Client réseau figé** : `ps-lab-netclient` est une copie de `game-netclient` au commit `b586317` | Project-s-lab / Project-S | le labo réseau mesure un client qui n'est plus celui du jeu | dépendre de `ps-netclient` par tag | X-P1-05 |
| DUP-3 | **Inférence en deux langages** : `inference.rs` (analytics) et `App\Stats\Inference` (PHP) | analytics / website | divergence numérique | **mitigé** : vecteurs partagés `tests/vectors/inference.json` testés des deux côtés. À garder tant que le site agrège en PHP ; disparaît si l'agrégation passe côté Rust | — (surveiller) |
| DUP-4 | **Deux modèles de visibilité** : `ps-visibility` (serveur, PIM anti-wallhack) et `sim.visible` (LOS) utilisé par analytics (`sightings.json`) | server / sim / analytics | les métriques de visibilité ne parlent pas de la même chose que l'anti-wallhack ; ni l'un ni l'autre ne gère FOV/flash pour l'analyse | un seul module de visibilité dans `ps-sim` (géométrie + fumée), consommé par le serveur et l'analyse ; la perception (FOV, flash) au-dessus | backlog E-007 |
| DUP-5 | **Six documents de statut** : Project-S `docs/status.md`, roadmap du site (`roadmap` des props), `docs/planned/*.md`, `docs/audit/sections.csv`, analytics `docs/inventory.md` et `docs/REPORT.md` | client, website, docs, analytics | états contradictoires (status.md : « cartes primitives », « pas de lecteur de replay ») | ce registre devient la source ; les autres pointent vers ses identifiants ; `build_registry.py --check` en CI | X-P1-06 |
| DUP-6 | **Dépôt et branches hérités** : `Projet-S-old` (privé) recopie ADR et docs ; ≈30 branches distantes fusionnées ou abandonnées (content 8, website 7, analytics 5, server 6…) | toute l'organisation | confusion sur la branche de référence | archiver Projet-S-old ; supprimer les branches fusionnées | X-P2-01 |
| DUP-7 | **Données de jeu recopiées** dans le site (`resources/lineups/game-data.json`, `engine.json`, outil `tools/site-data` en Rust) | website / content | copie générée et vérifiée (`npm run data:check`), mais **périmée** (0.5.0) dès que le workflow de contenu casse | garder la génération, rendre l'échec visible (alerte) au lieu de garder silencieusement l'ancienne copie | X-P0-02 |

## Vérifiés : pas de doublon

| Suspect | Conclusion |
|---|---|
| Physique des lineups vs physique du jeu | **une seule** : `ps-lineup` appelle `ps-sim` ; le .wasm est le même code (test de fidélité au bit près) |
| Format de replay | un seul conteneur `.psrp` ; `PSWR` (pistes web) est un format dérivé pour le navigateur, pas concurrent |
| Moteur de statistiques | un seul (`Project-s-analytics`) ; le site agrège des composantes, il ne recalcule pas les métriques |
| Viewers 2D et 3D | partagent la timeline (`tickRef`) et les mêmes pistes |
| Filtres du hub | un seul système (`effectiveFilters`), page puis widget |
| Registres | un registre de métriques (analytics), un registre de widgets (site) : rôles distincts |
| Coach | règles en Rust ; le site ne fait que traduire les codes (`coach.test.ts` vérifie les phrases) |
| Bases de données | une seule (SQLite du site) ; PostgreSQL prévu pour le Core, inexistant |

## Services disproportionnés

Aucun : il n'y a pas de microservice. À l'inverse, **il manque** un service
(collecte et analyse des replays) que le site remplace par un cron qui lit un dossier.
