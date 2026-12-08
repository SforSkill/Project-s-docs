# Phase 4 : journal de reprise

Pour reprendre la phase 4 sans refaire l’inventaire. État tâche par tâche : `audit/PHASE4_STATUS.md` ; mesures et limites : `audit/PHASE4_REPORT.md` ; reste à faire : `TODO.md` sur la branche `to-do`.

## Branches et PR (8/12/2026)

| Dépôt | Branche | PR | Contenu |
|---|---|---|---|
| Project-s-simulation | `feat/phase4-lineups` | #19 | moteur `ps-lineup`, `ps-lineup-wasm`, CLI `ps-lineup-cli` |
| Project-s-server | `feat/phase4-console` | #19 | commandes d’entraînement de la phase 4 (simulation `81721f8`) |
| Project-S | `feat/phase4-lineups` | #43 | console `lineup_*`, liens `projet-s://`, `--capture-lineup`, `tools/lineup_render.py` |
| Project-s-analytics | `feat/phase4-lineup-skill` | #9 | compétence `utility_lineups` |
| Project-s-website | `feat/phase4-lineups` | #18 | bibliothèque, Lineup Mastery, widget, jobs |

## Ordre de fusion

1. simulation#19, puis ré-épingler serveur et client sur le commit de `main` (ils doivent épingler la **même** révision, sinon deux copies des crates).
2. server#19 et Project-S#43.
3. analytics#9 et website#18 ensemble (le site copie `skill-tree.json`).

## Commandes utiles

- Recherche et mesures : `ps-lineup bench --content <contenu> --budget 200000`.
- Vérifier un lineup contre le jeu natif : `ps-lineup video-check --content <contenu> --record <lineup.json>`.
- Vidéo : `python3 tools/lineup_render.py render <lineup.json> --cuts short,full --store <dossier> --client <Project-S> --lineup-cli <ps-lineup> --data <contenu absolu>` (client Project-S, Xvfb).
- Analyse d’image d’un repère : `Project-S --capture-lineup <lineup.json> --clean --frames a..b --size WxH`, puis `ps-lineup vision --record <lineup.json> --capture a.png,b.png`.
- Site : `php artisan lineups:revalidate`, `lineups:pregenerate <carte>`, `lineups:review <id> approve|reject`, `lineups:attach-video <id> <dossier>`.

## Pièges rencontrés

- `--data` du client doit être un chemin absolu : sinon les modèles sont cherchés sous `target/debug/../content`.
- La CI de la simulation épingle le contenu v0.1.0 (pas de de_foundry) : un test qui dépend d’une carte récente doit l’ignorer si elle manque.
- Un nombre flottant entier perd son `.0` après un aller-retour JSON en PHP.
- Une image de vidéo contient le réticule et la surbrillance : ne jamais l’analyser comme image de repère (mode `--clean`).
