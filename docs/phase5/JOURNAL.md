# Phase 5 — journal de reprise

Domaines C, N, V, W, X du backlog (`audit/IMPLEMENTATION_BACKLOG.json`) + X-P0-02, X-P1-02, X-P1-04, X-P1-08.
Baseline : 140 tâches (3 P0, 46 P1, 25 P2, 66 P3). Clones : `/home/ubuntu/projet-s/p3/`.

Branches : website `feat/phase5-portal`, simulation `feat/phase5-damage-op`, client `fix/phase5-autotest-shots`, docs `docs/phase5-status`.

## Contraintes de l'environnement

- Pas de PHP ni d'accès Docker en local : PHPUnit, pint et les E2E Playwright tournent en CI (docker compose).
  Les preuves visuelles sont les captures Playwright téléversées en artefacts.
- Rendu logiciel (llvmpipe) : ~4 images/s pour le client.

## Entrées

### 2026-12-09

- X-P0-02 : reproduit avec la release alpha.10. Le client écrit `autotest-report.json` mais la capture à
  5 s montre l'écran de chargement (ciel flou), et quitter dans la même image que la demande de capture perd
  les fichiers (« Unknown window for screenshot »). Correctifs : capture.py attend 16 s et garde la capture
  à 10 s pour les clients ≤ alpha.10 ; le client compte ses captures depuis l'entrée en jeu, attend
  qu'elles soient écrites avant de quitter et l'annonce (`shots_from: in_game`).
- X-P1-04 : `ballistics.ts` supprimé ; `Op::Damage` ajouté à ps-sim-wasm (sim 1c288af). Trois divergences
  de la copie TS : pas de zone bras, multiplicateur torse forcé à 1, atténuation avant le mur.
