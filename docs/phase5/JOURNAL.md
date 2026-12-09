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
- Serveur (e83ee22, `feat/phase5-heartbeat`) : route publique `/heartbeat` (ServerHeartbeat du protocole :
  joueurs humains, capacité, version de données, tick p99) pour la page d'état du site.
- Website 683930b, PR website#20 (brouillon, ne pas fusionner) :
  - Hub v2 : registre de widgets généré (`tools/hub/registry.py`), dossiers, favoris, requêtes enregistrées,
    métriques personnelles (`App\Hub\Expression`, grammaire fermée), export CSV/JSON, `viz.tsx`.
    **Reste** : l'UI du hub (Hub.tsx, WidgetView, Editor) n'utilise pas encore les nouveaux types.
  - Équipes : `TeamRole` (matrice), `TeamAccess` (404 pour les équipes privées), `TeamStats`, `Compatibility`,
    scrims, playbooks versionnés (`PlaybookSchema`) et Map Planner sur `MapPlan`, scouting/recrutement.
  - Esport : `Bracket` (simple, double, toutes rondes ; byes), `Tournaments` (inscription, report/confirm,
    litiges, vérification sur matchs analysés). Bug trouvé à la relecture : clés numériques converties en
    entiers par PHP → comparaison stricte des liens cassée ; corrigé et couvert par `BracketTest`.
  - MatchSync stocke `intel` (role, dna, dna_counts de l'analyse).
  - Pages : Teams/Index, Teams/Show, Teams/Playbook, App/Teams, Scouting/Index, Esport/Index, Esport/Show.
  - PHP WebAssembly refusé par le classifieur : tests PHP uniquement en CI.
- Website 064bcae, 73edcff, 00e165c, 779f630 : UI du hub v2 (15 visualisations, conteneurs, checklist,
  journal, dossiers, favoris), explorateur statistique (`/app/explorer`, privé), Game Intel (`/intel` :
  statistiques, glossaire, mécaniques, callouts, équipements, versions), recherche globale (Ctrl+K, fautes,
  synonymes, deux langues, actions rapides), thème clair/sombre, flux RSS des devlogs.
- 0695137 : tests Intel/Search sur le registre de fixtures ; refus d'expressions comptés comme assertions.
- 426aa4f : page d'état `/status` (+ `/status.json`) sur les heartbeats ; `players` = null si aucun serveur
  ne répond (jamais de chiffre inventé). Méga-menu (`nav.ts`), menu mobile et pied de page groupés.
- 1fd02f7 (X-P1-02) : `php artisan site:indexing [--check]`. Rend le site avec l'indexation active, en
  interne, et vérifie pages publiques / privées / robots.txt, puis remet le drapeau. SITE_INDEXABLE reste
  à false : décision du propriétaire. Noindex : équipes à petit échantillon, tournois brouillons ou privés.
  Régression introduite ici dans `TournamentController::store` (argument en trop) : vue en CI, corrigée d01a9f4.
- 311bce3 (C-027) : mesure d'audience sans cookie ni IP stockée, DNT/GPC respectés, robots ignorés,
  agrégats journaliers purgés à 400 jours ; page `/privacy`.
- ded9602 : API v1 (clés hachées montrées une fois, scopes, quota journalier, clés de test avec données
  d'exemple marquées), OpenAPI 3.1 source de vérité (parité routes testée), SDK TypeScript et Python générés
  (`tools/sdk/generate.mjs --check`). Pas de SDK Rust.
- 93ae820, dcdfecd : galerie de modèles du hub (configuration seulement : ni journal, ni cases cochées, ni
  date de départ d'objectif, ni métriques non utilisées), versions, favoris, une utilisation par compte,
  masquage à 3 signalements, modération réservée aux admins (404 sinon) ; défis communautaires proposés →
  modérés, mesurés sur matchs finis analysés, classement des profils publics seulement ; `challenges:refresh`
  horaire ; bouton « Partager dans la galerie » dans les réglages de page du hub. `CommunityTest`.
- dcdfecd : erreur fatale en CI : `V1Controller::team()` déclarée deux fois (action et aide privée) →
  `teamRow()`/`tournamentRow()`. Le lint local ne voit que la syntaxe : ajouté un contrôle des noms de
  méthodes en double.
- CI website#20 au commit d01a9f4 : php (pint + PHPUnit) vert, frontend vert, rust vert.
- Client `fix/phase5-autotest-shots` : compile, clippy propre, formaté.
- État tâche par tâche : `audit/PHASE5_STATUS.md` (126 IMPLEMENTED dont 51 existants inchangés, 5 PARTIAL,
  1 BLOCKED, 8 NOT_DONE). Rien n'est fusionné.
- 1e3e75f : e2e. Playwright tourne en thème clair : le badge « disponible » de /download était à 4,4:1 →
  couleurs du thème clair portées à 4,5:1 sur graphite-3. Le groupe « Play » du méga-menu portait le même
  nom que le bouton du replay → l'e2e vise le bouton par son aria-label. L'e2e d'accessibilité nomme
  désormais les éléments fautifs. CI website#20 entièrement verte au commit 75d1b09 (php, frontend,
  rust, e2e).
- PR brouillons ouvertes : Project-s-simulation#20, Project-s-server#20, Project-s-docs#14.
- Client : en plus, la fin du run attend que les captures chronométrées soient prises (sinon un chargement
  lent sautait la dernière). fmt, clippy, `cargo test -p ps-client` (82 OK). PR brouillon Project-S#44.
- Fusion autorisée par le propriétaire. cargo deny échouait partout : serde 1.0.229 retiré de crates.io →
  1.0.230 dans les trois Cargo.lock. Fusions (squash) : simulation#20 1a499a3, server#20 c1cd61f,
  Project-S#44 7a33882 (admin : revue requise), website#20 51e0127. CI de main et déploiement verts ;
  production : /status, /gallery, /challenges, /developers, /intel, /api/v1/openapi.json → 200 ; API sans clé
  → 401 ; robots toujours noindex. /status.json : aucun serveur configuré (SITE_STATUS_SERVERS à poser).
  Main du site avant la fusion : 8636983 (retour arrière possible : migrations additives).
