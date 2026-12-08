# Phase 4 : état des tâches BL-357 à BL-492 et X-P1-07 (8/12/2026)

Domaines P (Smart Lineup), Q (repères de position et de visée), R (robustesse), S (vidéos), T (console, liens, sécurité) et U (base de connaissances, Lineup Mastery). Source des tâches : `IMPLEMENTATION_BACKLOG.json`. Ce fichier ne modifie pas le registre généré : il donne l’état après la phase 4. Mesures, vidéos et limites : [`PHASE4_REPORT.md`](PHASE4_REPORT.md).

PR de la phase 4 : Project-s-simulation#19, Project-s-server#19, Project-S#43 (client), Project-s-analytics#9, Project-s-website#18.

Statuts : `IMPLEMENTED` = code, tests et doc dans une PR (reste la fusion et la vérification en production) ; `PARTIAL` = une partie livrée ; `DATA_REQUIRED` = algorithme livré, données humaines nécessaires ; `BLOCKED` = dépend d’un domaine absent ; `NOT_DONE` = non fait. Tout ce qui reste est dans `TODO.md` sur la branche `to-do`.

| Statut | Tâches |
|---|---|
| BLOCKED | 1 |
| DATA_REQUIRED | 6 |
| IMPLEMENTED | 106 |
| NOT_DONE | 1 |
| PARTIAL | 23 |

| Tâche | Registre | P | Titre | Statut | Preuve | Reste |
|---|---|---|---|---|---|---|
| BL-357 | P-001 | P1 | Simulateur manuel | IMPLEMENTED | Project-s-website#18 : .wasm reconstruit depuis Project-s-simulation#19 (81721f8), contenu 0.5.0 ; sauts et enregistrement | fusion ; déploiement |
| BL-358 | P-004 | P3 | Sélection depuis une map 3D | PARTIAL | Project-S#43 : aperçu 3D du lineup en jeu (lineup_preview) ; site : plan 2D | choix de la position dans une vue 3D du site |
| BL-359 | P-009 | P2 | Configuration du mouvement | IMPLEMENTED | Project-s-simulation#19 : Motion still/run/jump/run+jump simulés par ps_movement ; Project-s-website#18 : lancers sautés dans le calculateur | course dans le calculateur web |
| BL-360 | P-010 | P3 | Configuration du timing | IMPLEMENTED | Project-s-simulation#19 : release_tick, ticks de course, timing σ dans le Monte Carlo | — |
| BL-361 | P-012 | P3 | Collisions (lineups) | IMPLEMENTED | Project-s-simulation#19 : rebonds et collisions = code natif ; tests de fidélité (arêtes) ; video-check bit à bit | — |
| BL-362 | P-018 | P1 | Parité physique avec le moteur natif | IMPLEMENTED | Project-s-simulation#19 : lancers immobiles, en course et sautés identiques au natif (fidelity) ; Project-s-website#18 : .wasm = 81721f8 | fusion ; déploiement du .wasm |
| BL-363 | P-019 | P3 | Recherche automatique | IMPLEMENTED | Project-s-simulation#19 : grille + raffinement compass + Monte Carlo + Pareto | optimum non garanti (heuristique, documenté) |
| BL-364 | P-021 | P3 | Recherche depuis une zone | IMPLEMENTED | Project-s-simulation#19 : floors sous le clip de toit ; bench : 10 solutions sur 4 cartes dont ps_citadel (10 ancrées) | — |
| BL-365 | P-022 | P3 | Recherche inverse | IMPLEMENTED | Project-s-simulation#19 : SearchMode inverse (depuis la cible, max_distance) ; bench pregenerate | — |
| BL-366 | P-023 | P3 | Recherche depuis un replay | IMPLEMENTED | Project-s-simulation#19 : ps-lineup replay (import exact < 1e-3, même détonation, test) | depuis le site |
| BL-367 | P-024 | P3 | Recherche multicritère | PARTIAL | Project-s-simulation#19 : profils Balanced/Reproducible/Precise/Fast, Pareto | poids non justifiés par des données (DATA) |
| BL-368 | P-026 | P2 | Raffinement | IMPLEMENTED | Project-s-simulation#19 : raffinement compass 2° → 0,02° | — |
| BL-369 | P-027 | P2 | Optimisation | IMPLEMENTED | Project-s-simulation#19 : optimisation + réserve de budget Monte Carlo | — |
| BL-370 | P-028 | P2 | Validation native | IMPLEMENTED | Project-s-simulation#19 : video-check rejoue chaque lineup dans une Sim d’entraînement complète (bit à bit) | — |
| BL-371 | P-029 | P3 | Comparaison des solutions | IMPLEMENTED | Project-s-simulation#19 : Pareto, scores comparables ; Project-s-website#18 : tri qualité/fiabilité/facilité | — |
| BL-372 | P-030 | P2 | Progression de recherche | IMPLEMENTED | existant ; inchangé | — |
| BL-373 | P-031 | P2 | Annulation | IMPLEMENTED | existant ; inchangé | — |
| BL-374 | P-032 | P3 | Cache | IMPLEMENTED | Project-s-simulation#19 : EvalCache (clé FNV), testé (2e recherche évalue moins) | — |
| BL-375 | P-033 | P2 | Budgets de calcul | IMPLEMENTED | Project-s-simulation#19 : budget, réserve de robustesse, refus des grilles trop grandes | — |
| BL-376 | Q-001 | P3 | Position Anchor Engine | PARTIAL | Project-s-simulation#19 : coins, bouts de mur, niches, piliers/caisses ; toute la carte (floors) : 43 à 238 repères par carte | reproductibilité humaine non mesurée (DATA) |
| BL-377 | Q-002 | P3 | Crosshair Anchor Engine | PARTIAL | Project-s-simulation#19 : coins, jointures de matériaux, contraste, taille par FOV/résolution, unicité ; vision sur rendu réel propre (--clean) : repère présent au pixel près, contraste 0,62, stable entre 960x540 et 1920x1080 (0,95), mais coin très ouvert (Harris 0) : voir PHASE4_REPORT.md | calibration humaine ; analyse d’images à grande échelle |
| BL-378 | Q-003 | P3 | Détection des coins de murs | IMPLEMENTED | Project-s-simulation#19 : coins convexes et concaves | — |
| BL-379 | Q-004 | P3 | Intersections | IMPLEMENTED | Project-s-simulation#19 : coins concaves (intersection murs/sol/plafond) | — |
| BL-380 | Q-005 | P3 | Bordures | IMPLEMENTED | Project-s-simulation#19 : bouts de mur (bord exact) | — |
| BL-381 | Q-006 | P3 | Renfoncements | IMPLEMENTED | Project-s-simulation#19 : Niche (renfoncement fermé sur 3 côtés) | — |
| BL-382 | Q-007 | P3 | Piliers | IMPLEMENTED | Project-s-simulation#19 : Feature::Pillar (objet touché) | — |
| BL-383 | Q-008 | P3 | Caisses | PARTIAL | Project-s-simulation#19 : Feature::Crate pour les brushes ; constat : caisse d’habillage creuse sur de_foundry (rendu ≠ collision) | props GLB du client non connus de la simulation |
| BL-384 | Q-009 | P3 | Changements de textures | PARTIAL | Project-s-simulation#19 : jointures de matériaux (couleurs de rendu de materials.toml) | textures elles-mêmes non analysées côté simulation |
| BL-385 | Q-010 | P3 | Transitions de matériaux | IMPLEMENTED | Project-s-simulation#19 : jointures béton/brique, bois/métal… | — |
| BL-386 | Q-011 | P3 | Décals statiques | NOT_DONE | aucun décalque dans la simulation ; jamais décrit comme repère | décalques à exporter du client si on veut les utiliser |
| BL-387 | Q-012 | P3 | Repères architecturaux | PARTIAL | Project-s-simulation#19 : callouts et repères géométriques | — |
| BL-388 | Q-013 | P3 | Positions de blocage naturelles | IMPLEMENTED | Project-s-simulation#19 : coins et niches = blocage naturel de la hitbox (trace_box) | — |
| BL-389 | Q-014 | P3 | Validation de l'accessibilité | IMPLEMENTED | Project-s-simulation#19 : reachable, route_from_spawn | — |
| BL-390 | Q-015 | P3 | Détection de repères visibles | PARTIAL | Project-s-simulation#19 : vision (Harris, Shi-Tomasi, FAST-9, lignes) sur captures réelles ; Project-S#43 : --capture-lineup --clean | mesure sur l’ensemble des lineups |
| BL-391 | Q-016 | P3 | Analyse du contraste | IMPLEMENTED | Project-s-simulation#19 : Michelson sur matériaux + contraste image (vision) | — |
| BL-392 | Q-017 | P3 | Analyse de l'unicité | IMPLEMENTED | Project-s-simulation#19 : unicité angulaire + NCC locale (vision) | — |
| BL-393 | Q-018 | P3 | Analyse de la stabilité | PARTIAL | Project-s-simulation#19 : stabilité entre résolutions (vision, stability) | ombres dynamiques non simulées |
| BL-394 | Q-019 | P3 | Compatibilité multi-FOV | PARTIAL | Project-s-simulation#19 : FOV 84° Hor+, taille apparente par ratio | un seul FOV de jeu (pas de réglage FOV dans le client) |
| BL-395 | Q-020 | P3 | Compatibilité multi-résolution | IMPLEMENTED | Project-s-simulation#19 : screen_compat (6 px minimum) ; vision à 960x540 et 1920x1080 | — |
| BL-396 | Q-021 | P3 | Compatibilité multi-qualité graphique | PARTIAL | rendu logiciel uniquement (pas de GPU) | réglages graphiques à comparer sur GPU |
| BL-397 | Q-022 | P3 | Recherche conjointe position/visée | IMPLEMENTED | Project-s-simulation#19 : anchored_only / required_landmark ; ps_citadel : 10 solutions ancrées | — |
| BL-398 | Q-023 | P3 | Instructions automatiques | IMPLEMENTED | Project-s-simulation#19 : PlacementStep::fr + instructions de visée ; Project-S#43 : sous-titres vidéo | — |
| BL-399 | Q-024 | P3 | Classement selon la facilité de reproduction | DATA_REQUIRED | Project-s-simulation#19 : difficulté et mémorisation estimées | calibration (tentatives humaines) |
| BL-400 | R-001 | P3 | Simulation Monte Carlo | IMPLEMENTED | existant ; Wilson, arrêt adaptatif | — |
| BL-401 | R-002 | P3 | Variations de position | DATA_REQUIRED | existant | σ non mesurés (F8) |
| BL-402 | R-003 | P3 | Variations de visée | DATA_REQUIRED | existant | σ non mesurés (F8) |
| BL-403 | R-004 | P3 | Variations de timing | IMPLEMENTED | Project-s-simulation#19 : timing σ 16/40 ms dans le Monte Carlo | σ à calibrer |
| BL-404 | R-005 | P3 | Variations de mouvement | PARTIAL | Project-s-simulation#19 : timing du relâchement en mouvement | direction et durée de course non perturbées (documenté) |
| BL-405 | R-006 | P2 | Analyse de sensibilité | IMPLEMENTED | Project-s-simulation#19 : sensitivity par axe, testé (wasm + natif) | — |
| BL-406 | R-007 | P3 | Taux de réussite | IMPLEMENTED | existant | — |
| BL-407 | R-008 | P3 | Incertitude | IMPLEMENTED | existant (Wilson 95 %) | — |
| BL-408 | R-009 | P3 | Tolérance aux erreurs | DATA_REQUIRED | Project-s-simulation#19 : tolerance_map testé | aucune mesure humaine (F8) |
| BL-409 | R-010 | P3 | Difficulté | PARTIAL | Project-s-simulation#19 : Difficulty::estimate ; observée après 20 tentatives (website#18) | seuils non calibrés ; un lineup sauté a été classé « facile » (à revoir) |
| BL-410 | R-011 | P3 | Mémorisation | PARTIAL | Project-s-simulation#19 : score de mémorisation | non calibré |
| BL-411 | R-012 | P3 | Lineup Quality Score | PARTIAL | Project-s-simulation#19 : 10 critères, Lineup Quality Score | non calibré |
| BL-412 | R-013 | P3 | Classement multicritère | IMPLEMENTED | Project-s-simulation#19 : Pareto + profils | — |
| BL-413 | R-014 | P3 | Validation humaine | DATA_REQUIRED | Project-s-website#18 : tentatives enregistrées (Lineup Mastery) | tests de reproduction humains |
| BL-414 | R-015 | P3 | Calibration (robustesse) | DATA_REQUIRED | Project-s-simulation#19 : calibrate (≥ 200 tentatives) | aucune donnée |
| BL-415 | S-001 | P3 | Véritable map texturée | IMPLEMENTED | Project-S#43 : --capture-lineup (vraie carte texturée, habillage GLB, personnage), tools/lineup_render.py ; vidéo réelle produite (voir rapport) | rendu logiciel (pas de GPU) : 2 à 3 s par image |
| BL-416 | S-002 | P3 | Véritables matériaux | IMPLEMENTED | Project-S#43 : --capture-lineup (vraie carte texturée, habillage GLB, personnage), tools/lineup_render.py ; vidéo réelle produite (voir rapport) | rendu logiciel (pas de GPU) : 2 à 3 s par image |
| BL-417 | S-003 | P3 | Véritables équipements | PARTIAL | Project-S#43 : --capture-lineup (vraie carte texturée, habillage GLB, personnage), tools/lineup_render.py ; vidéo réelle produite (voir rapport) ; grenade sphère 2 u | pas de modèle de grenade ni de bras en 1re personne |
| BL-418 | S-004 | P3 | Vue première personne (vidéo) | PARTIAL | Project-S#43 : --capture-lineup (vraie carte texturée, habillage GLB, personnage), tools/lineup_render.py ; vidéo réelle produite (voir rapport) | pas de bras/arme en vue subjective |
| BL-419 | S-005 | P3 | Position exacte du joueur | IMPLEMENTED | Project-S#43 : position = setpos du record ; plan Project-s-simulation#19 (video) | — |
| BL-420 | S-006 | P3 | Orientation exacte | IMPLEMENTED | Project-S#43 : vue = setang du record ; plan Project-s-simulation#19 (video) | — |
| BL-421 | S-007 | P3 | Crosshair (vidéo) | IMPLEMENTED | Project-S#43 : réticule dessiné en vue subjective ; plan Project-s-simulation#19 (video) | — |
| BL-422 | S-008 | P3 | Repère de placement | IMPLEMENTED | Project-S#43 : segment Placement + coordonnées ; plan Project-s-simulation#19 (video) | — |
| BL-423 | S-009 | P3 | Repère de visée | IMPLEMENTED | Project-S#43 : segment Repère, surbrillance du point ; plan Project-s-simulation#19 (video) | — |
| BL-424 | S-010 | P3 | Instructions (vidéo) | IMPLEMENTED | Project-S#43 : sous-titres et surimpressions en français ; plan Project-s-simulation#19 (video) | — |
| BL-425 | S-011 | P3 | Lancer | IMPLEMENTED | Project-S#43 : pose de lancer du personnage ; plan Project-s-simulation#19 (video) | — |
| BL-426 | S-012 | P3 | Trajectoire (vidéo) | IMPLEMENTED | Project-S#43 : trace de la trajectoire simulée ; plan Project-s-simulation#19 (video) | — |
| BL-427 | S-013 | P3 | Collisions (vidéo) | IMPLEMENTED | Project-S#43 : rebonds marqués ; plan Project-s-simulation#19 (video) | — |
| BL-428 | S-014 | P3 | Rebonds (vidéo) | IMPLEMENTED | Project-S#43 : rebonds marqués ; plan Project-s-simulation#19 (video) | — |
| BL-429 | S-015 | P3 | Résultat final | IMPLEMENTED | Project-S#43 : fumée à son rayon réel ; plan Project-s-simulation#19 (video) | — |
| BL-430 | S-016 | P3 | Aperçu interactif | IMPLEMENTED | Project-S#43 : lineup_preview (trajectoire en jeu) | — |
| BL-431 | S-017 | P3 | Vidéo explicative | IMPLEMENTED | Project-S#43 : coupe full | rendu lent sans GPU |
| BL-432 | S-018 | P3 | Vidéo courte | IMPLEMENTED | Project-S#43 : coupe short (vidéo réelle 9,8 s) | — |
| BL-433 | S-019 | P3 | Captures | IMPLEMENTED | Project-S#43 : captures PNG (visée, résultat), lineup_capture | — |
| BL-434 | S-020 | P3 | Miniatures | IMPLEMENTED | Project-S#43 : thumb.jpg et card.jpg 1200x630 | — |
| BL-435 | S-021 | P3 | Encodage | IMPLEMENTED | Project-S#43 : mp4 (x264) et webm (VP9), validation des images | — |
| BL-436 | S-022 | P3 | Stockage (vidéos) | IMPLEMENTED | Project-S#43 : magasin à clé de contenu (cache) ; Project-s-website#18 : lineups:attach-video | stockage de production |
| BL-437 | S-023 | P3 | Lecture depuis le site | IMPLEMENTED | Project-s-website#18 : lecteur vidéo sur la carte du lineup | déploiement |
| BL-438 | S-024 | P3 | Validation de la fidélité physique (vidéo) | IMPLEMENTED | Project-s-simulation#19 : video-check bit à bit avant chaque rendu | — |
| BL-439 | T-001 | P3 | setpos | IMPLEMENTED | existant ; Project-s-server#19 : table et sécurité | officiel en protocole 1 (F1) |
| BL-440 | T-002 | P3 | getpos | IMPLEMENTED | existant ; Project-s-server#19 : table et sécurité | officiel en protocole 1 (F1) |
| BL-441 | T-003 | P3 | getpos_exact | IMPLEMENTED | Project-s-server#19 : getpos_exact (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-442 | T-004 | P3 | setang | IMPLEMENTED | existant ; Project-s-server#19 : table et sécurité | officiel en protocole 1 (F1) |
| BL-443 | T-005 | P3 | getang | IMPLEMENTED | Project-s-server#19 : getang (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-444 | T-006 | P3 | lookat | IMPLEMENTED | Project-s-server#19 : lookat (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-445 | T-007 | P3 | getlookat | IMPLEMENTED | Project-s-server#19 : getlookat (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-446 | T-008 | P3 | getstate | IMPLEMENTED | Project-s-server#19 : getstate (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-447 | T-009 | P3 | setstance | IMPLEMENTED | existant ; Project-s-server#19 : table et sécurité | officiel en protocole 1 (F1) |
| BL-448 | T-010 | P3 | setvelocity | IMPLEMENTED | Project-s-server#19 : setvelocity (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-449 | T-011 | P2 | give | IMPLEMENTED | Project-s-server#19 : give (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-450 | T-012 | P2 | reset_round | IMPLEMENTED | Project-s-server#19 : reset_round (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-451 | T-013 | P3 | reset_position | IMPLEMENTED | Project-s-server#19 : reset_position (entraînement ; refusé en compétition) ; Project-S#43 : console | fusion ; déploiement |
| BL-452 | T-014 | P2 | lineup_load | IMPLEMENTED | Project-S#43 : lineup_load (tests console) | fusion |
| BL-453 | T-015 | P3 | lineup_preview | IMPLEMENTED | Project-S#43 : lineup_preview (tests console) | fusion |
| BL-454 | T-016 | P3 | lineup_test | IMPLEMENTED | Project-S#43 : lineup_test (tests console) | fusion |
| BL-455 | T-017 | P3 | lineup_reset | IMPLEMENTED | Project-S#43 : lineup_reset (tests console) | fusion |
| BL-456 | T-018 | P3 | lineup_capture | IMPLEMENTED | Project-S#43 : lineup_capture (tests console) | fusion |
| BL-457 | T-020 | P2 | Import des coordonnées | IMPLEMENTED | Project-S#43 : lineup_load lit un record ; Project-s-website#18 : bloc de commandes exact | — |
| BL-458 | T-021 | P2 | Chargement d'un stuff par identifiant | IMPLEMENTED | Project-S#43 : lineup_load <id16> dans le dossier lineups | — |
| BL-459 | T-022 | P2 | Deep links | IMPLEMENTED | Project-S#43 : projet-s://lineup/<16hex>[?mode=train|preview], format fermé, jamais de commande ; Project-s-website#18 : lien par lineup | enregistrement du schéma d’URL par l’installeur |
| BL-460 | T-023 | P2 | Lancement des sessions d'entraînement | PARTIAL | Project-S#43 : le lien ouvre une session d’entraînement (Practice) | installeur/launcher |
| BL-461 | T-025 | P0 | Compatibilité des versions | PARTIAL | inchangé | serveur officiel en protocole 1 (F1) |
| BL-462 | T-026 | P2 | Restrictions côté serveur | IMPLEMENTED | Project-s-server#19 : tests | — |
| BL-463 | T-027 | P2 | Blocage des commandes privilégiées en compétition | IMPLEMENTED | Project-s-server#19 : give, setvelocity, reset_round, lookat, getpos_exact refusés en compétition ; hash du replay identique | — |
| BL-464 | U-001 | P2 | Bibliothèque personnelle | IMPLEMENTED | Project-s-website#18 : bibliothèque personnelle | fusion ; déploiement |
| BL-465 | U-002 | P3 | Bibliothèque d'équipe | BLOCKED | — | pas de domaine équipes sur le site |
| BL-466 | U-003 | P3 | Bibliothèque communautaire | IMPLEMENTED | Project-s-website#18 : communauté | fusion ; déploiement |
| BL-467 | U-004 | P3 | Brouillons | IMPLEMENTED | Project-s-website#18 : brouillons privés | fusion ; déploiement |
| BL-468 | U-005 | P3 | Favoris (lineups) | IMPLEMENTED | Project-s-website#18 : favoris | fusion ; déploiement |
| BL-469 | U-006 | P3 | Collections (lineups) | IMPLEMENTED | Project-s-website#18 : collections | fusion ; déploiement |
| BL-470 | U-007 | P3 | Publication volontaire | IMPLEMENTED | Project-s-website#18 : publication volontaire, jamais automatique | fusion ; déploiement |
| BL-471 | U-008 | P3 | Partage (lineups) | IMPLEMENTED | Project-s-website#18 : lien de partage et lien de jeu par lineup | fusion ; déploiement |
| BL-472 | U-009 | P3 | Tags | IMPLEMENTED | Project-s-website#18 : tags | fusion ; déploiement |
| BL-473 | U-010 | P3 | Recherche (lineups) | IMPLEMENTED | Project-s-website#18 : recherche texte | fusion ; déploiement |
| BL-474 | U-011 | P3 | Filtres (lineups) | IMPLEMENTED | Project-s-website#18 : filtres et tris | fusion ; déploiement |
| BL-475 | U-012 | P3 | Vidéos (lineups) | IMPLEMENTED | Project-s-website#18 : vidéos sur la carte | fusion ; déploiement |
| BL-476 | U-014 | P3 | Détection des doublons | IMPLEMENTED | Project-s-website#18 : doublons (mesure du moteur portée en PHP) | fusion ; déploiement |
| BL-477 | U-015 | P3 | Variantes | IMPLEMENTED | Project-s-website#18 : variantes | fusion ; déploiement |
| BL-478 | U-016 | P3 | Validation communautaire | PARTIAL | Project-s-website#18 : favoris et signalements comptés | pas de vote/validation communautaire structurée |
| BL-479 | U-017 | P3 | Signalement | IMPLEMENTED | Project-s-website#18 : signalement | fusion ; déploiement |
| BL-480 | U-018 | P3 | Versionnement (lineups) | IMPLEMENTED | Project-s-website#18 : versions conservées (lineup_versions) | fusion ; déploiement |
| BL-481 | U-019 | P3 | Revalidation après patch | IMPLEMENTED | Project-s-website#18 : lineups:revalidate | fusion ; déploiement |
| BL-482 | U-020 | P3 | Régénération des vidéos | IMPLEMENTED | Project-s-website#18 : video_stale + pipeline de rendu | fusion ; déploiement |
| BL-483 | U-021 | P3 | Proposition de remplacement | IMPLEMENTED | Project-s-website#18 : propositions de remplacement | fusion ; déploiement |
| BL-484 | U-022 | P3 | Prégénération de stuffs pour les nouvelles maps | IMPLEMENTED | Project-s-website#18 : lineups:pregenerate + validation map designers | fusion ; déploiement |
| BL-485 | U-023 | P3 | Exercices d'apprentissage | PARTIAL | Project-s-website#18 : essais notés avec niveau d’aide ; Project-S#43 : lineup_test | exercices guidés dans l’Académie |
| BL-486 | U-024 | P3 | Suivi des tentatives | IMPLEMENTED | Project-s-website#18 : lineup_attempts (entraînement/compétition) | envoi automatique depuis le jeu |
| BL-487 | U-025 | P3 | Taux de réussite (joueur) | IMPLEMENTED | Project-s-website#18 : taux de réussite, intervalle de Wilson | — |
| BL-488 | U-026 | P3 | Erreurs de placement | PARTIAL | Project-s-website#18 : erreur de placement enregistrée (error_kind) | mesure automatique en jeu |
| BL-489 | U-027 | P3 | Erreurs de visée | PARTIAL | Project-s-website#18 : erreur de visée enregistrée (error_kind) | mesure automatique en jeu |
| BL-490 | U-028 | P3 | Progression (lineups) | IMPLEMENTED | Project-s-website#18 : progression, régularité | — |
| BL-491 | U-029 | P3 | Maîtrise (lineups) | IMPLEMENTED | Project-s-website#18 : 5 étapes, entraînement seulement | seuils non calibrés |
| BL-492 | U-030 | P3 | Intégration au Skill Tree | IMPLEMENTED | Project-s-analytics#9 : compétence utility_lineups ; Project-s-website#18 : arbre + widget utility_specialist | — |
| X-P1-07 | R-006, A-016 | P1 | Tester robust::tolerance_map ; tests dédiés flash et molotov | IMPLEMENTED | Project-s-simulation#19 : tests de tolerance_map et sensitivity, flash et molotov | — |
