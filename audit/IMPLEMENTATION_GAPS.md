# Écarts d'implémentation (07/12/2026)

Fichier généré par `build_registry.py` depuis le registre. Une ligne peut apparaître dans plusieurs groupes. Chaque ligne a sa tâche dans `IMPLEMENTATION_BACKLOG.json` (champ `registry_id`).

## A — Jeu et moteur

**Partiel ou code seul** (1)

- `A-026` Direction artistique semi-réaliste — contradiction « semi-réaliste » (demande) / DA stylisée (décision) : arbitrage requis

**Non calibré ou en attente de données humaines** (1)

- `A-033` Client Linux — jamais lancée par un humain

## B — Netcode et matchmaking

**Absent** (12)

- `B-009` Authentification des joueurs — dépend du Core
- `B-012` Restauration des sessions — F7
- `B-014` Matchmaking — F7 ; seuls des types de messages existent
- `B-015` Algorithme d'équilibrage des équipes — 0 occurrence (glicko, trueskill, équilibrage)
- `B-016` MMR — 0 occurrence
- `B-017` Elo — 0 calcul Elo
- `B-018` Rangs — aucun code trouvé dans les 15 dépôts
- `B-019` Saisons — 0 occurrence « season »
- `B-020` Classements — 0 occurrence « leaderboard »
- `B-022` Premades — aucun code trouvé dans les 15 dépôts
- `B-027` Protection contre le boosting — 0 occurrence
- `B-031` Liste de serveurs — Project-S status.md, limite 6

**Partiel ou code seul** (9)

- `B-010` Sessions de jeu (tickets) — aucun émetteur ni vérificateur (F7)
- `B-011` Reconnexion — pas de reprise de slot ni de verrou de match
- `B-013` Files d'attente — aucun service (F7)
- `B-021` Groupes de joueurs (party) — ids.rs PartyId, events.rs
- `B-023` Allocation des serveurs — aucun orchestrateur (docs/planned/orchestrator.md) ; SDK Agones non intégré
- `B-024` Gestion des abandons — results.rs abandoned ; sanctions.rs
- `B-025` Annulation des matchs — events.rs MatchmakingCancelled
- `B-026` Validation des résultats — pas de résultat officiel signé ni stocké
- `B-028` Intégrité compétitive (anti-triche, sanctions) — aucun anti-triche client (docs/planned/anticheat.md)

## C — Site officiel

**Absent** (8)

- `C-004` Vidéos du véritable jeu — aucune vidéo servie ; captures CI seulement (website#3)
- `C-012` Launcher — docs/planned/launcher.md
- `C-013` Mises à jour automatiques du jeu — aucun mécanisme
- `C-014` Statut des serveurs — aucune route (routes/web.php)
- `C-015` Nombre de joueurs — aucun code trouvé dans les 15 dépôts
- `C-018` Thèmes (clair/sombre) — aucun sélecteur dans components/layout
- `C-027` Analytics respectueux de la vie privée — aucun outil (Plausible, Umami, Matomo)
- `C-028` Suivi des conversions — dépend de l'analytics du site

**Bloqué** (1)

- `C-025` Pages indexables — décision : SITE_INDEXABLE=true

**Partiel ou code seul** (4)

- `C-016` Onboarding — pas de parcours guidé
- `C-026` Partage des performances — aucune donnée (F3) ; pas d'image de partage
- `C-029` Intégrations communautaires — ni Discord ni forum
- `C-030` Automatisation des contenus (release → site) — bloquée depuis alpha.9 (F4)

**En production sans données réelles** (1)

- `C-026` Partage des performances — aucune donnée (F3) ; pas d'image de partage

**Implémenté sans aucun test** (2)

- `C-025` Pages indexables — décision : SITE_INDEXABLE=true
- `C-026` Partage des performances — aucune donnée (F3) ; pas d'image de partage

## D — Ultimate Analytics Engine

**Absent** (15)

- `D-004` Flick — détection non écrite
- `D-005` Tracking — aim/tracking : 3 planned
- `D-009` Positioning — nécessite une représentation de carte (zones, navmesh)
- `D-016` Game Sense — dépend de l'Information State Engine
- `D-017` Decision Making — decision/rotation, decision/counterfactual planned
- `D-018` Awareness — aucune donnée audio dans le replay
- `D-019` Space Creation — space : 3 planned
- `D-020` Teamplay — teamplay : 3 planned
- `D-021` Communication — aucun canal instrumenté
- `D-022` Objectives — les événements bombe existent (match.json bomb)
- `D-023` Adaptability — adaptability : 2 planned
- `D-024` Predictability — adaptability/predictability planned
- `D-026` Win Impact — dépend de xR / WPA
- `D-027` Technical Performance — technical : 4 planned ; pas de télémétrie client dans le replay
- `D-028` Learning & Progression — progression : 2 planned

**Partiel ou code seul** (4)

- `D-007` Recoil — compensation non mesurée
- `D-012` Trading — UA §20 : fenêtre dynamique et faisabilité
- `D-015` Clutch — clutch : 2 tested, 2 planned (xC)
- `D-031` Couverture 300–500 métriques — il manque au moins 207 métriques calculées pour le seuil bas

**En production sans données réelles** (15)

- `D-001` Statistiques générales (K, D, A, ADR, KAST, HS %, K/D, survie, MVP) — aucune donnée réelle en production (F3)
- `D-002` Aim — précision (premier tir, tête, précision) — aim/precision 5 tested, 2 planned
- `D-003` Acquisition (réaction, temps jusqu'aux dégâts) — seuils non calibrés (F8)
- `D-006` Crosshair Placement — pré-visée sans modèle de visibilité complet
- `D-007` Recoil — compensation non mesurée
- `D-008` Movement — peek et routes non mesurés
- `D-010` Duel Efficiency — duels : 2 experimental, 5 planned (xD)
- `D-011` Opening — opening/entry 4 tested
- `D-012` Trading — UA §20 : fenêtre dynamique et faisabilité
- `D-013` Utility — fumée : aucune métrique calculée
- `D-014` Economy — economy : 7 tested, 2 planned ; correctif money_spent=0 (analytics#2)
- `D-015` Clutch — clutch : 2 tested, 2 planned (xC)
- `D-025` Consistency — general/consistency 2 tested
- `D-029` Contexte des kills (distance, pénétration, fumée, flash) — kills : 10 tested
- `D-030` Usage des armes — weapons/usage 2 tested

**Non calibré ou en attente de données humaines** (3)

- `D-003` Acquisition (réaction, temps jusqu'aux dégâts) — seuils non calibrés (F8)
- `D-006` Crosshair Placement — pré-visée sans modèle de visibilité complet
- `D-010` Duel Efficiency — duels : 2 experimental, 5 planned (xD)

**Implémenté sans aucun test** (15)

- `D-004` Flick — détection non écrite
- `D-005` Tracking — aim/tracking : 3 planned
- `D-009` Positioning — nécessite une représentation de carte (zones, navmesh)
- `D-016` Game Sense — dépend de l'Information State Engine
- `D-017` Decision Making — decision/rotation, decision/counterfactual planned
- `D-018` Awareness — aucune donnée audio dans le replay
- `D-019` Space Creation — space : 3 planned
- `D-020` Teamplay — teamplay : 3 planned
- `D-022` Objectives — les événements bombe existent (match.json bomb)
- `D-023` Adaptability — adaptability : 2 planned
- `D-024` Predictability — adaptability/predictability planned
- `D-026` Win Impact — dépend de xR / WPA
- `D-027` Technical Performance — technical : 4 planned ; pas de télémétrie client dans le replay
- `D-028` Learning & Progression — progression : 2 planned
- `D-031` Couverture 300–500 métriques — il manque au moins 207 métriques calculées pour le seuil bas

## E — Algorithmes propriétaires

**Absent** (17)

- `E-002` Model Registry — 0 occurrence
- `E-004` Feature Store — 0 occurrence ; calcul mutualisé = collect.rs par tick
- `E-011` Flick Detection — aim/flick planned
- `E-012` Tracking (algorithme) — aucun code trouvé dans les 15 dépôts
- `E-015` Positioning Intelligence — aucune zone ni navmesh
- `E-018` Space Creation (algorithme) — aucun code trouvé dans les 15 dépôts
- `E-021` Information State Engine — aucun code trouvé dans les 15 dépôts
- `E-022` Decision Intelligence — aucun code trouvé dans les 15 dépôts
- `E-024` Death Cause Analysis — death_analysis/causes planned
- `E-025` Adaptability Engine — aucun code trouvé dans les 15 dépôts
- `E-026` Teamplay Intelligence — aucun code trouvé dans les 15 dépôts
- `E-027` Learning Engine — aucun code trouvé dans les 15 dépôts
- `E-028` Technical Performance Engine — pas de FPS, ping ni pertes dans le replay
- `E-030` Normalisation contextuelle — aucune normalisation par carte, rôle ou rang
- `E-034` Gestion du cold start — 0 occurrence
- `E-035` Détection des dérives — aucun code trouvé dans les 15 dépôts
- `E-036` Protection contre le farming — règle bots_are_test_data seulement

**Partiel ou code seul** (8)

- `E-007` Visibility Engine (analytics) — pas de visibilité perceptive (fumée, flash, FOV) unifiée
- `E-009` Interaction Detection Engine — kills, trades, clutch, openings ; peek, rotation, utilisation d'équipement non
- `E-010` Aim Reconstruction — detail.rs (erreur angulaire par tir) ; ShotAnalyzer
- `E-013` Recoil Reconstruction — compensation idéale vs réelle non calculée
- `E-017` Trading Intelligence — fenêtre fixe
- `E-019` Utility Intelligence — flash : ennemis aveuglés, durée ; fumée non analysée
- `E-020` Economy Intelligence — economy/decisions planned
- `E-033` Reprocessing historique — aucun job de retraitement

**En production sans données réelles** (17)

- `E-001` Metric Registry — registry.rs (2 253 lignes) ; catalog.json ; App\Stats\Catalog ; 0 identifiant dupliqué
- `E-003` Widget Registry — aucun type lineup ni expérience
- `E-005` Data Quality Engine — pas de quarantaine
- `E-006` Data Lineage — non exploité par le site
- `E-007` Visibility Engine (analytics) — pas de visibilité perceptive (fumée, flash, FOV) unifiée
- `E-008` Reconstruction temporelle — re-simulation tick à tick (collect.rs) ; final_state_hash vérifié
- `E-009` Interaction Detection Engine — kills, trades, clutch, openings ; peek, rotation, utilisation d'équipement non
- `E-010` Aim Reconstruction — detail.rs (erreur angulaire par tir) ; ShotAnalyzer
- `E-013` Recoil Reconstruction — compensation idéale vs réelle non calculée
- `E-014` Movement Analytics — movement 12 tested
- `E-016` Duel Detection — duels/outcome experimental
- `E-017` Trading Intelligence — fenêtre fixe
- `E-019` Utility Intelligence — flash : ennemis aveuglés, durée ; fumée non analysée
- `E-020` Economy Intelligence — economy/decisions planned
- `E-023` Counterfactual Analysis — bots uniquement
- `E-029` Query Planner — agrégation PHP à la requête
- `E-031` Intervalles d'incertitude — inference.rs ; App\Stats\Inference ; vecteurs partagés tests/vectors/inference.json

**Non calibré ou en attente de données humaines** (3)

- `E-016` Duel Detection — duels/outcome experimental
- `E-023` Counterfactual Analysis — bots uniquement
- `E-032` Calibration — F8

**Implémenté sans aucun test** (2)

- `E-024` Death Cause Analysis — death_analysis/causes planned
- `E-032` Calibration — F8

## F — Scores et modèles

**Absent** (21)

- `F-002` S-Aim — rating/components planned
- `F-003` S-Movement — aucun code trouvé dans les 15 dépôts
- `F-004` S-Position — aucun code trouvé dans les 15 dépôts
- `F-005` S-Impact — aucun code trouvé dans les 15 dépôts
- `F-006` S-Decision — aucun code trouvé dans les 15 dépôts
- `F-007` S-Space — aucun code trouvé dans les 15 dépôts
- `F-008` S-Team — aucun code trouvé dans les 15 dépôts
- `F-009` S-Awareness — aucun code trouvé dans les 15 dépôts
- `F-010` S-Utility — aucun code trouvé dans les 15 dépôts
- `F-011` S-Economy — aucun code trouvé dans les 15 dépôts
- `F-012` S-Adapt — aucun code trouvé dans les 15 dépôts
- `F-013` S-Consistency — aucun code trouvé dans les 15 dépôts
- `F-014` S-Growth — aucun code trouvé dans les 15 dépôts
- `F-015` Expected Duel — xD — F8
- `F-016` Expected Round — xR — F8
- `F-017` Expected Clutch — xC — F8
- `F-018` Win Probability Added — WPA — F8
- `F-019` Duel Above Expected — DAE — dépend de xD
- `F-020` Teammate Interference Score — TIS — teamplay/interference planned
- `F-021` Decision Regret — DR — decision/counterfactual planned
- `F-022` Death Cause Analysis — DCA — death_analysis/causes planned

**En production sans données réelles** (1)

- `F-001` S-Rating — références (KPR 0,68, ADR 75…) non calibrées ; composantes kills, survie, dégâts non bornées

**Non calibré ou en attente de données humaines** (1)

- `F-001` S-Rating — références (KPR 0,68, ADR 75…) non calibrées ; composantes kills, survie, dégâts non bornées

**Implémenté sans aucun test** (7)

- `F-015` Expected Duel — xD — F8
- `F-016` Expected Round — xR — F8
- `F-017` Expected Clutch — xC — F8
- `F-018` Win Probability Added — WPA — F8
- `F-020` Teammate Interference Score — TIS — teamplay/interference planned
- `F-021` Decision Regret — DR — decision/counterfactual planned
- `F-022` Death Cause Analysis — DCA — death_analysis/causes planned

## G — Profils et analyses des matchs

**Absent** (5)

- `G-005` Radar de compétences — 0 occurrence
- `G-007` Records — aucun code trouvé dans les 15 dépôts
- `G-011` Heatmaps — 0 occurrence
- `G-012` Matrice des duels — les données existent (kills killer/victim)
- `G-013` Probabilité de victoire — dépend de xR / WPA

**Partiel ou code seul** (5)

- `G-004` Comparaison des joueurs — pas de comparaison entre deux joueurs
- `G-006` Progression — widget trend
- `G-008` Scoreboards personnalisables — colonnes fixes
- `G-010` Timeline — pas de timeline annotée (MP §15.2)
- `G-017` Liens vers les événements sources — pas d'URL partageable par événement

**En production sans données réelles** (13)

- `G-001` Profils publics — aucune donnée liable (F3)
- `G-002` Profils privés (espace joueur) — aucune donnée réelle (F3)
- `G-003` Historique des matchs — idem
- `G-004` Comparaison des joueurs — pas de comparaison entre deux joueurs
- `G-006` Progression — widget trend
- `G-008` Scoreboards personnalisables — colonnes fixes
- `G-009` Statistiques par round — rounds[] de match.json
- `G-010` Timeline — pas de timeline annotée (MP §15.2)
- `G-014` Analyses détaillées — detail.rs ; DetailSections.tsx ; detail.test.ts
- `G-015` Diagnostics (coach) — non calibré
- `G-016` Highlights — pas de clip
- `G-017` Liens vers les événements sources — pas d'URL partageable par événement
- `G-018` Page de match publique (vitrine) — aucun match en production (example=null)

**Implémenté sans aucun test** (1)

- `G-004` Comparaison des joueurs — pas de comparaison entre deux joueurs

## H — Replays

**Absent** (17)

- `H-006` Compression — aucune compression des trames
- `H-007` Index temporels — seek par re-simulation
- `H-009` Replay 3D texturé — Scene3D.tsx : capsules et cônes, sans modèles ni textures
- `H-010` Vue première personne — aucun code trouvé dans les 15 dépôts
- `H-017` Impacts — aucun code trouvé dans les 15 dépôts
- `H-018` Hitboxes (replay) — aucun code trouvé dans les 15 dépôts
- `H-024` Annotations — aucun code trouvé dans les 15 dépôts
- `H-025` Notes (replay) — aucun code trouvé dans les 15 dépôts
- `H-026` Marqueurs — aucun code trouvé dans les 15 dépôts
- `H-027` Favoris (replay) — aucun code trouvé dans les 15 dépôts
- `H-028` Collections (replay) — aucun code trouvé dans les 15 dépôts
- `H-029` Playlists — aucun code trouvé dans les 15 dépôts
- `H-030` Clips — aucun code trouvé dans les 15 dépôts
- `H-032` Export vidéo — 0 occurrence ffmpeg / MediaRecorder
- `H-033` Partage (replay) — pas de lien horodaté
- `H-034` Rétention — aucune purge
- `H-035` Lecteur de replay dans le client — Project-S status.md, limite 1

**Partiel ou code seul** (7)

- `H-003` Snapshots (état) — entrées enregistrées, état reconstruit par re-simulation
- `H-011` Vue troisième personne — suivi d'un joueur + OrbitControls
- `H-015` Suivi des équipements — arme tenue non affichée
- `H-016` Trajectoires — pas de traces de balles
- `H-019` Dégâts (replay) — damage.json, ShotAnalyzer
- `H-020` Cônes de vision — pas de FOV réel
- `H-023` Sélection des événements — saut aux kills

**En production sans données réelles** (14)

- `H-004` Keyframes — non persistées
- `H-008` Replay 2D — aucun match en production (F3)
- `H-011` Vue troisième personne — suivi d'un joueur + OrbitControls
- `H-012` Caméra libre — OrbitControls
- `H-013` Vue aérienne — replay 2D vue de dessus
- `H-014` Suivi des joueurs — prop follow
- `H-015` Suivi des équipements — arme tenue non affichée
- `H-016` Trajectoires — pas de traces de balles
- `H-019` Dégâts (replay) — damage.json, ShotAnalyzer
- `H-020` Cônes de vision — pas de FOV réel
- `H-021` Timeline commune 2D/3D — tickRef partagé
- `H-022` Sélection des rounds — rNN.pswr par round
- `H-023` Sélection des événements — saut aux kills
- `H-031` Highlights automatiques — non montés en clip

**Implémenté sans aucun test** (6)

- `H-011` Vue troisième personne — suivi d'un joueur + OrbitControls
- `H-015` Suivi des équipements — arme tenue non affichée
- `H-016` Trajectoires — pas de traces de balles
- `H-019` Dégâts (replay) — damage.json, ShotAnalyzer
- `H-020` Cônes de vision — pas de FOV réel
- `H-023` Sélection des événements — saut aux kills

## I — Replay & Retry

**Absent** (7)

- `I-005` Ghost Replay — aucun code trouvé dans les 15 dépôts
- `I-006` Reactive Bots — aucun code trouvé dans les 15 dépôts
- `I-007` Behaviour Simulation — aucun code trouvé dans les 15 dépôts
- `I-008` Scenario Variations — aucun code trouvé dans les 15 dépôts
- `I-010` Lancement depuis le site — dépend de T
- `I-011` Lancement depuis le jeu — aucun code trouvé dans les 15 dépôts
- `I-012` Transformation en exercice — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (3)

- `I-001` Reprise d'une situation réelle — aucun chargement dans le client
- `I-002` Restauration d'un état jouable — non jouable par un humain
- `I-013` Isolation des statistiques compétitives — pas de stockage officiel (F7)

**En production sans données réelles** (5)

- `I-001` Reprise d'une situation réelle — aucun chargement dans le client
- `I-002` Restauration d'un état jouable — non jouable par un humain
- `I-003` Checkpoints — keyframes de branch.rs
- `I-004` Branching Replay Engine — ps-sim-net::branch ; 2 tests de divergence ; plafonds anti-replay hostile
- `I-009` Comparaison des alternatives — bots uniquement

**Non calibré ou en attente de données humaines** (1)

- `I-009` Comparaison des alternatives — bots uniquement

**Implémenté sans aucun test** (2)

- `I-001` Reprise d'une situation réelle — aucun chargement dans le client
- `I-002` Restauration d'un état jouable — non jouable par un humain

## J — Coaching

**Absent** (8)

- `J-003` Erreurs récurrentes — pas d'agrégation multi-matchs des conseils
- `J-004` Causes des morts — DCA planned
- `J-005` Analyse des décisions — aucun code trouvé dans les 15 dépôts
- `J-008` Rapports périodiques — aucun code trouvé dans les 15 dépôts
- `J-010` Programmes d'entraînement — aucun code trouvé dans les 15 dépôts
- `J-011` Détection des régressions — aucun code trouvé dans les 15 dépôts
- `J-012` Assistant analytique personnel — aucun code trouvé dans les 15 dépôts
- `J-013` Interrogation des statistiques en langage naturel — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (5)

- `J-002` Forces et faiblesses — percentiles vides (F8)
- `J-006` Recommandations contextualisées — drills.rs (table conseil → exercice)
- `J-007` Replays associés — pas de lien vers l'instant
- `J-009` Objectifs — widget goal
- `J-014` Génération de dashboards personnalisés — pas de génération depuis les données du joueur

**En production sans données réelles** (6)

- `J-001` Rapports post-match — 6 règles ; non calibré
- `J-002` Forces et faiblesses — percentiles vides (F8)
- `J-006` Recommandations contextualisées — drills.rs (table conseil → exercice)
- `J-007` Replays associés — pas de lien vers l'instant
- `J-009` Objectifs — widget goal
- `J-014` Génération de dashboards personnalisés — pas de génération depuis les données du joueur

**Implémenté sans aucun test** (1)

- `J-007` Replays associés — pas de lien vers l'instant

## K — Academy

**Absent** (12)

- `K-001` Aim Trainer web — aucune route ; /en/academy → 404
- `K-003` Flick Trainer — aucun code trouvé dans les 15 dépôts
- `K-004` Tracking Trainer — aucun code trouvé dans les 15 dépôts
- `K-006` Movement Trainer — aucun code trouvé dans les 15 dépôts
- `K-007` Counter-strafe Trainer — aucun code trouvé dans les 15 dépôts
- `K-008` Crosshair Generator — cvars cl_crosshair* ; aucun générateur ni code de partage
- `K-010` Map Explorer 3D — aucun code trouvé dans les 15 dépôts
- `K-011` Scenario Generator — aucun code trouvé dans les 15 dépôts
- `K-013` Difficulté adaptative — aucun code trouvé dans les 15 dépôts
- `K-014` Répétition espacée — aucun code trouvé dans les 15 dépôts
- `K-015` Classements (Academy) — aucun code trouvé dans les 15 dépôts
- `K-016` Records (Academy) — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (4)

- `K-002` Aim Trainer natif — ni exercice chronométré ni score
- `K-005` Recoil Simulator — pas interactif
- `K-009` Map Explorer 2D — MapPlan (/maps/{id})
- `K-012` Entraînements générés depuis les erreurs — aucun exercice jouable

**En production sans données réelles** (1)

- `K-012` Entraînements générés depuis les erreurs — aucun exercice jouable

**Non calibré ou en attente de données humaines** (1)

- `K-017` Mesure du transfert vers les matchs réels — F8

## L — Project S Lab

**Absent** (7)

- `L-001` Comparaison des sensibilités — aucun code trouvé dans les 15 dépôts
- `L-002` Comparaison des crosshairs — aucun code trouvé dans les 15 dépôts
- `L-003` Comparaison des résolutions — aucun code trouvé dans les 15 dépôts
- `L-004` Comparaison des configurations — aucun code trouvé dans les 15 dépôts
- `L-005` Comparaison des routines — aucun code trouvé dans les 15 dépôts
- `L-009` Historique des expériences — aucun code trouvé dans les 15 dépôts
- `L-010` Mesure de progression (Lab) — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (1)

- `L-012` Comparaison avant/après — non relié à une expérience

**En production sans données réelles** (1)

- `L-012` Comparaison avant/après — non relié à une expérience

**Non calibré ou en attente de données humaines** (4)

- `L-006` Expériences A/B — ni interface ni données humaines appariées
- `L-007` Tests croisés (ABBA) — idem
- `L-008` Randomisation — idem
- `L-011` Incertitude (Lab) — idem

**Implémenté sans aucun test** (1)

- `L-012` Comparaison avant/après — non relié à une expérience

## M — Player DNA, Role Intelligence et Skill Tree

**Absent** (8)

- `M-003` Profils mixtes — aucun code trouvé dans les 15 dépôts
- `M-004` Clustering — aucun code trouvé dans les 15 dépôts
- `M-006` Synergie — aucun code trouvé dans les 15 dépôts
- `M-009` Comparaison contextualisée par rôle — aucun code trouvé dans les 15 dépôts
- `M-011` Compétences mécaniques — contenu non écrit
- `M-012` Compétences tactiques — aucun code trouvé dans les 15 dépôts
- `M-013` Compétences collectives — aucun code trouvé dans les 15 dépôts
- `M-016` Replays associés (skill tree) — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (5)

- `M-005` Compatibilité entre joueurs — similarité DNA
- `M-008` Détection par action, round et match — rôle par match uniquement
- `M-015` Exercices associés — drills.rs
- `M-017` Niveaux de maîtrise — statuts du moteur
- `M-018` Niveaux de confiance — intervalles d'inference.rs

**En production sans données réelles** (9)

- `M-001` Signature comportementale — percentiles vides (F8) ; non affichée
- `M-002` Styles de jeu — idem
- `M-005` Compatibilité entre joueurs — similarité DNA
- `M-007` Détection dynamique des rôles — seuils non calibrés
- `M-008` Détection par action, round et match — rôle par match uniquement
- `M-010` Arbre de compétences (moteur) — contenu et seuils non écrits ; non affiché
- `M-015` Exercices associés — drills.rs
- `M-017` Niveaux de maîtrise — statuts du moteur
- `M-018` Niveaux de confiance — intervalles d'inference.rs

**Non calibré ou en attente de données humaines** (4)

- `M-001` Signature comportementale — percentiles vides (F8) ; non affichée
- `M-002` Styles de jeu — idem
- `M-007` Détection dynamique des rôles — seuils non calibrés
- `M-014` Progression réelle — F8

**Implémenté sans aucun test** (1)

- `M-017` Niveaux de maîtrise — statuts du moteur

## N — Personal Hub

**Absent** (8)

- `N-008` Sections — une grille par page
- `N-011` Groupes — filtres de groupe (UA §53) absents
- `N-028` Favoris — aucun code trouvé dans les 15 dépôts
- `N-029` Métriques personnalisées — langage de métriques non écrit (UA §55)
- `N-032` Drill-down — 0 occurrence
- `N-035` Partage — pas de lien de partage
- `N-036` Galerie communautaire — 16 profils fixes ; pas de marketplace (UA §60)
- `N-054` Profil Utility Specialist — presets.json : 16 profils, pas d'utility

**Partiel ou code seul** (5)

- `N-009` Colonnes — pas de colonnes nommées
- `N-010` Onglets — pas d'onglets dans une page
- `N-022` Configuration des graphiques — ni axe ni échelle
- `N-030` Explorateur statistique — pas d'explorateur libre (UA §54)
- `N-031` Requêtes sauvegardées — une requête = un widget sauvegardé

**En production sans données réelles** (46)

- `N-001` Pages multiples — aucune donnée réelle (F3)
- `N-002` Création de pages — addPage
- `N-003` Suppression de pages — removePage
- `N-004` Duplication de pages — duplicatePage
- `N-005` Réorganisation des pages — pas de glisser-déposer des onglets
- `N-006` Drag and drop des widgets — Grid.tsx onPointerDown ; moveWidget, settle
- `N-007` Redimensionnement — resizeWidget, clampSize
- `N-009` Colonnes — pas de colonnes nommées
- `N-010` Onglets — pas d'onglets dans une page
- `N-012` Grille responsive — readingOrder() en mobile
- `N-013` Mode édition — Editor.tsx
- `N-014` Mode consultation — Hub.tsx
- `N-015` Historique (annuler / rétablir) — record, undo, redo ; LIMIT_HISTORY 100
- `N-016` Restauration (révisions) — table workspace_revisions ; route hub.restore ; HubTest
- `N-017` Sauvegarde automatique — PUT /app/hub/workspace
- `N-018` Widgets génériques — 11 types
- `N-019` Bibliothèque de widgets — Editor.tsx
- `N-020` Recherche de widgets — Editor.tsx
- `N-021` Configuration des métriques — compatible(metric, type)
- `N-022` Configuration des graphiques — ni axe ni échelle
- `N-023` Filtres globaux — filtres de page (période, carte, mode, résultat, N derniers)
- `N-024` Filtres locaux — effectiveFilters
- `N-025` Comparaisons — widget compare
- `N-026` Objectifs — widget goal, goalProgress
- `N-027` Notes — widget note
- `N-030` Explorateur statistique — pas d'explorateur libre (UA §54)
- `N-031` Requêtes sauvegardées — une requête = un widget sauvegardé
- `N-033` Import — importPages()
- `N-034` Export — toTemplate() (configuration sans notes)
- `N-037` Confidentialité — hub privé (auth) ; profil public opt-in ; démo jamais lue par les profils
- `N-038` Profil Essential — presets.json essential
- `N-039` Profil Competitive — presets.json competitive
- `N-040` Profil Aim Specialist — presets.json aim
- `N-041` Profil Tactical Player — presets.json tactical
- `N-042` Profil Entry Player — presets.json entry
- `N-043` Profil Support Player — presets.json support
- `N-044` Profil Sniper — presets.json sniper
- `N-045` Profil IGL — presets.json igl
- `N-046` Profil Coach — presets.json coach
- `N-047` Profil Analyst — presets.json analyst
- `N-048` Profil Improvement — presets.json improvement
- `N-049` Profil Technical — widgets techniques sans métrique calculée (technical 0/4)
- `N-050` Profil Content Creator — presets.json creator
- `N-051` Profil Minimalist — presets.json minimalist
- `N-052` Profil Ultimate — presets.json ultimate
- `N-053` Profil Blank Canvas — presets.json blank

**Implémenté sans aucun test** (1)

- `N-031` Requêtes sauvegardées — une requête = un widget sauvegardé

## O — Meta Analytics

**Absent** (14)

- `O-001` Statistiques globales — dépend de données réelles (F3)
- `O-002` Statistiques des armes — weapons/usage par joueur seulement
- `O-003` Statistiques des maps — aucun code trouvé dans les 15 dépôts
- `O-004` Statistiques des équipements — aucun code trouvé dans les 15 dépôts
- `O-005` Statistiques des positions — aucun code trouvé dans les 15 dépôts
- `O-006` Statistiques des stratégies — aucun code trouvé dans les 15 dépôts
- `O-008` Statistiques par rôle — aucun code trouvé dans les 15 dépôts
- `O-009` Statistiques par côté — aucun code trouvé dans les 15 dépôts
- `O-010` Tendances — aucun code trouvé dans les 15 dépôts
- `O-011` Comparaisons entre patchs — aucun code trouvé dans les 15 dépôts
- `O-013` Classements (meta) — aucun code trouvé dans les 15 dépôts
- `O-014` Heatmaps communautaires — aucun code trouvé dans les 15 dépôts
- `O-015` Explorateur statistique avancé — aucun code trouvé dans les 15 dépôts
- `O-016` Dashboard d'équilibrage pour les développeurs — aucun code trouvé dans les 15 dépôts

**Bloqué** (2)

- `O-007` Statistiques par rang — pas de rangs (domaine B)
- `O-012` Comparaisons entre saisons — pas de saisons (domaine B)

## P — Smart Lineup Engine

**Absent** (5)

- `P-004` Sélection depuis une map 3D — aucun code trouvé dans les 15 dépôts
- `P-009` Configuration du mouvement — lancers en course et sautés non pris en charge (throw.rs)
- `P-022` Recherche inverse — aucun code trouvé dans les 15 dépôts
- `P-023` Recherche depuis un replay — aucun code trouvé dans les 15 dépôts
- `P-032` Cache — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (3)

- `P-010` Configuration du timing — pas de relâchement libre
- `P-024` Recherche multicritère — pondérations non justifiées par des données
- `P-029` Comparaison des solutions — liste triée

## Q — Smart Landmark Engine

**Absent** (11)

- `Q-007` Piliers — aucun code trouvé dans les 15 dépôts
- `Q-008` Caisses — props inconnus de la simulation
- `Q-009` Changements de textures — textures inconnues de la simulation
- `Q-010` Transitions de matériaux — aucun code trouvé dans les 15 dépôts
- `Q-011` Décals statiques — aucun code trouvé dans les 15 dépôts
- `Q-016` Analyse du contraste — nécessite le rendu
- `Q-017` Analyse de l'unicité — aucun code trouvé dans les 15 dépôts
- `Q-018` Analyse de la stabilité — aucun code trouvé dans les 15 dépôts
- `Q-019` Compatibilité multi-FOV — aucun code trouvé dans les 15 dépôts
- `Q-020` Compatibilité multi-résolution — aucun code trouvé dans les 15 dépôts
- `Q-021` Compatibilité multi-qualité graphique — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (10)

- `Q-002` Crosshair Anchor Engine — FOV, résolution et qualité ignorés
- `Q-004` Intersections — coins concaves et convexes
- `Q-005` Bordures — bouts de murs
- `Q-006` Renfoncements — coins concaves
- `Q-012` Repères architecturaux — géométrie des brushes
- `Q-013` Positions de blocage naturelles — coins
- `Q-015` Détection de repères visibles — visibilité géométrique
- `Q-022` Recherche conjointe position/visée — ps_citadel : 0 solution ancrée
- `Q-023` Instructions automatiques — pas d'instructions rédigées
- `Q-024` Classement selon la facilité de reproduction — non calibré

## R — Robustness Engine

**Absent** (3)

- `R-005` Variations de mouvement — lancers en mouvement non pris en charge
- `R-010` Difficulté — 0 occurrence dans ps-lineup et le site
- `R-011` Mémorisation — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (4)

- `R-004` Variations de timing — aucun code trouvé dans les 15 dépôts
- `R-006` Analyse de sensibilité — aucun test (audit du 04/12, anomalie 9)
- `R-012` Lineup Quality Score — non calibré
- `R-013` Classement multicritère — score.rs

**Non calibré ou en attente de données humaines** (3)

- `R-009` Tolérance aux erreurs — aucune mesure humaine (F8)
- `R-014` Validation humaine — F8
- `R-015` Calibration (robustesse) — F8

**Implémenté sans aucun test** (1)

- `R-006` Analyse de sensibilité — aucun test (audit du 04/12, anomalie 9)

## S — Vidéos automatiques des stuffs

**Absent** (21)

- `S-001` Véritable map texturée — le client sait capturer (capture.rs, autotest) : base possible
- `S-002` Véritables matériaux — aucun code trouvé dans les 15 dépôts
- `S-003` Véritables équipements — aucun code trouvé dans les 15 dépôts
- `S-004` Vue première personne (vidéo) — aucun code trouvé dans les 15 dépôts
- `S-005` Position exacte du joueur — aucun code trouvé dans les 15 dépôts
- `S-006` Orientation exacte — aucun code trouvé dans les 15 dépôts
- `S-007` Crosshair (vidéo) — aucun code trouvé dans les 15 dépôts
- `S-008` Repère de placement — aucun code trouvé dans les 15 dépôts
- `S-009` Repère de visée — aucun code trouvé dans les 15 dépôts
- `S-010` Instructions (vidéo) — aucun code trouvé dans les 15 dépôts
- `S-011` Lancer — aucun code trouvé dans les 15 dépôts
- `S-012` Trajectoire (vidéo) — aucun code trouvé dans les 15 dépôts
- `S-013` Collisions (vidéo) — aucun code trouvé dans les 15 dépôts
- `S-014` Rebonds (vidéo) — aucun code trouvé dans les 15 dépôts
- `S-015` Résultat final — aucun code trouvé dans les 15 dépôts
- `S-017` Vidéo explicative — aucun code trouvé dans les 15 dépôts
- `S-018` Vidéo courte — aucun code trouvé dans les 15 dépôts
- `S-021` Encodage — aucun code trouvé dans les 15 dépôts
- `S-022` Stockage (vidéos) — aucun code trouvé dans les 15 dépôts
- `S-023` Lecture depuis le site — CSP media-src 'self' prête, aucun média
- `S-024` Validation de la fidélité physique (vidéo) — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (3)

- `S-016` Aperçu interactif — trajectoire sur le plan 2D du calculateur
- `S-019` Captures — scènes, pas lineups ; bloquées (F4)
- `S-020` Miniatures — pas de lineups

**Implémenté sans aucun test** (1)

- `S-016` Aperçu interactif — trajectoire sur le plan 2D du calculateur

## T — Console et intégration native

**Absent** (15)

- `T-003` getpos_exact — getpos imprime déjà un bloc de commandes
- `T-005` getang — inclus dans getpos
- `T-007` getlookat — aucun code trouvé dans les 15 dépôts
- `T-008` getstate — aucun code trouvé dans les 15 dépôts
- `T-010` setvelocity — aucun code trouvé dans les 15 dépôts
- `T-011` give — aucun code trouvé dans les 15 dépôts
- `T-012` reset_round — méthode interne des bots seulement (bots/team.rs)
- `T-013` reset_position — aucun code trouvé dans les 15 dépôts
- `T-014` lineup_load — aucun code trouvé dans les 15 dépôts
- `T-015` lineup_preview — aucun code trouvé dans les 15 dépôts
- `T-016` lineup_test — aucun code trouvé dans les 15 dépôts
- `T-017` lineup_reset — aucun code trouvé dans les 15 dépôts
- `T-018` lineup_capture — aucun code trouvé dans les 15 dépôts
- `T-021` Chargement d'un stuff par identifiant — ids par contenu (export.rs) sans commande
- `T-022` Deep links — aucun schéma d'URL enregistré

**Partiel ou code seul** (4)

- `T-006` lookat — pas de commande console
- `T-020` Import des coordonnées — collage d'un bloc getpos dans la console
- `T-023` Lancement des sessions d'entraînement — pas depuis le site
- `T-025` Compatibilité des versions — protocole 2 publié, serveur officiel en 1 (F1) ; COMPATIBILITY_MATRIX.md arrêtée à 2026.11-alpha.1

## U — Lineup Knowledge Base et Lineup Mastery

**Absent** (24)

- `U-001` Bibliothèque personnelle — aucun stockage par compte
- `U-003` Bibliothèque communautaire — aucun code trouvé dans les 15 dépôts
- `U-004` Brouillons — aucun code trouvé dans les 15 dépôts
- `U-005` Favoris (lineups) — aucun code trouvé dans les 15 dépôts
- `U-006` Collections (lineups) — aucun code trouvé dans les 15 dépôts
- `U-007` Publication volontaire — aucun code trouvé dans les 15 dépôts
- `U-009` Tags — aucun code trouvé dans les 15 dépôts
- `U-010` Recherche (lineups) — aucun code trouvé dans les 15 dépôts
- `U-011` Filtres (lineups) — aucun code trouvé dans les 15 dépôts
- `U-012` Vidéos (lineups) — voir domaine S
- `U-015` Variantes — aucun code trouvé dans les 15 dépôts
- `U-016` Validation communautaire — aucun code trouvé dans les 15 dépôts
- `U-017` Signalement — aucun code trouvé dans les 15 dépôts
- `U-020` Régénération des vidéos — aucun code trouvé dans les 15 dépôts
- `U-021` Proposition de remplacement — aucun code trouvé dans les 15 dépôts
- `U-022` Prégénération de stuffs pour les nouvelles maps — aucun code trouvé dans les 15 dépôts
- `U-023` Exercices d'apprentissage — aucun code trouvé dans les 15 dépôts
- `U-024` Suivi des tentatives — aucun code trouvé dans les 15 dépôts
- `U-025` Taux de réussite (joueur) — aucun code trouvé dans les 15 dépôts
- `U-026` Erreurs de placement — aucun code trouvé dans les 15 dépôts
- `U-027` Erreurs de visée — aucun code trouvé dans les 15 dépôts
- `U-028` Progression (lineups) — aucun code trouvé dans les 15 dépôts
- `U-029` Maîtrise (lineups) — aucun code trouvé dans les 15 dépôts
- `U-030` Intégration au Skill Tree — aucun code trouvé dans les 15 dépôts

**Bloqué** (1)

- `U-002` Bibliothèque d'équipe — pas d'équipes (domaine V)

**Partiel ou code seul** (4)

- `U-008` Partage (lineups) — pas de lien vers un lineup précis
- `U-014` Détection des doublons — id par contenu (export.rs)
- `U-018` Versionnement (lineups) — hash de contenu (export.rs)
- `U-019` Revalidation après patch — aucun job

**Implémenté sans aucun test** (1)

- `U-008` Partage (lineups) — pas de lien vers un lineup précis

## V — Teams, Scouting et Esport

**Absent** (26)

- `V-001` Création d'équipes — 0 occurrence ; /en/teams → 404
- `V-002` Gestion des membres — aucun code trouvé dans les 15 dépôts
- `V-003` Rôles (équipe) — aucun code trouvé dans les 15 dépôts
- `V-004` Permissions (équipe) — aucun code trouvé dans les 15 dépôts
- `V-005` Roster — aucun code trouvé dans les 15 dépôts
- `V-006` Statistiques collectives — aucun code trouvé dans les 15 dépôts
- `V-007` Comparaisons (équipes) — aucun code trouvé dans les 15 dépôts
- `V-008` Synergie (équipe) — aucun code trouvé dans les 15 dépôts
- `V-009` Scouting — aucun code trouvé dans les 15 dépôts
- `V-010` Recrutement — aucun code trouvé dans les 15 dépôts
- `V-011` Scrim Tracker — aucun code trouvé dans les 15 dépôts
- `V-012` Playbooks — aucun code trouvé dans les 15 dépôts
- `V-013` Map Planner — aucun code trouvé dans les 15 dépôts
- `V-014` Bibliothèque d'utilitaires — aucun code trouvé dans les 15 dépôts
- `V-015` Stuffs d'équipe — aucun code trouvé dans les 15 dépôts
- `V-016` Annotations collectives — aucun code trouvé dans les 15 dépôts
- `V-017` Analyse collective des replays — aucun code trouvé dans les 15 dépôts
- `V-019` Tournament Hub — aucun code trouvé dans les 15 dépôts
- `V-020` Tournois — aucun code trouvé dans les 15 dépôts
- `V-021` Brackets — aucun code trouvé dans les 15 dépôts
- `V-022` Calendrier — aucun code trouvé dans les 15 dépôts
- `V-023` Classements (esport) — aucun code trouvé dans les 15 dépôts
- `V-024` Esport Database — aucun code trouvé dans les 15 dépôts
- `V-025` Profils compétitifs — aucun code trouvé dans les 15 dépôts
- `V-026` Challenges communautaires — aucun code trouvé dans les 15 dépôts
- `V-027` Outils de création de contenu — profil « Content Creator » du hub seulement

**Partiel ou code seul** (1)

- `V-018` Coach Dashboard — pas multi-joueurs

**En production sans données réelles** (1)

- `V-018` Coach Dashboard — pas multi-joueurs

## W — Game Intel et recherche globale

**Absent** (9)

- `W-009` Glossaire — glossaire développeur dans Project-s-docs seulement
- `W-010` Comparaison des versions — aucun code trouvé dans les 15 dépôts
- `W-011` Recherche globale — /en/search → 404 ; aucun composant
- `W-012` Autocomplétion — aucun code trouvé dans les 15 dépôts
- `W-013` Tolérance aux fautes — aucun code trouvé dans les 15 dépôts
- `W-014` Alias — aucun code trouvé dans les 15 dépôts
- `W-015` Synonymes — aucun code trouvé dans les 15 dépôts
- `W-016` Recherche multilingue — aucun code trouvé dans les 15 dépôts
- `W-017` Actions rapides — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (4)

- `W-002` Encyclopédie des équipements — armure et kit non décrits
- `W-006` Callouts — pas de liste de callouts
- `W-007` Documentation des mécaniques — /gameplay ; docs/ de la simulation (GitHub)
- `W-008` Documentation des statistiques — /stats ; docs/metrics.md (GitHub)

## X — Developer Platform

**Absent** (13)

- `X-001` API publique — F7
- `X-002` Versionnement de l'API — aucun code trouvé dans les 15 dépôts
- `X-003` Documentation OpenAPI — 0 spécification OpenAPI
- `X-004` Authentification (API) — aucun code trouvé dans les 15 dépôts
- `X-005` Clés API — aucun code trouvé dans les 15 dépôts
- `X-006` Scopes — aucun code trouvé dans les 15 dépôts
- `X-007` Quotas — aucun code trouvé dans les 15 dépôts
- `X-009` SDK Rust — aucun code trouvé dans les 15 dépôts
- `X-010` SDK TypeScript — aucun code trouvé dans les 15 dépôts
- `X-011` SDK Python — aucun code trouvé dans les 15 dépôts
- `X-012` Environnement de test (API) — aucun code trouvé dans les 15 dépôts
- `X-013` Exemples — aucun code trouvé dans les 15 dépôts
- `X-014` Accès aux données autorisées — aucun code trouvé dans les 15 dépôts

**Partiel ou code seul** (1)

- `X-008` Rate limiting — pas d'API à limiter

## Y — Environnement créatif

**Absent** (3)

- `Y-002` Meshy — 0 occurrence
- `Y-004` Microsoft TRELLIS2 — 0 occurrence
- `Y-005` ArtCraft — 0 occurrence

**Partiel ou code seul** (8)

- `Y-003` Tripo — TripoSG ≠ service Tripo ; forme sans texture
- `Y-008` Commande /process-create — essayée seulement jusqu'à la demande d'autorisation (docs/bilan.md)
- `Y-009` Commande /process-stop — idem
- `Y-013` Génération de modèles — modèle simple 3,6 s ; caisse avec LOD 18,6 s
- `Y-014` Génération de textures — TextureCraft 15,7 s ; SDXL
- `Y-015` Création des maps — aucun playtest humain
- `Y-016` Validation des assets — « caisse-ia-nettoyee » passe les contrôles avec un débris visible
- `Y-017` Validation des collisions — métadonnées de collision du pipeline GLB

## Z — Architecture et qualité technique

**Absent** (5)

- `Z-005` Traitements asynchrones — matches:sync chaque minute (cron Laravel) ; aucune file de jobs
- `Z-006` Workers analytiques — ps-analyze est une CLI lancée à la main (F3)
- `Z-007` Workers de rendu — aucun code trouvé dans les 15 dépôts
- `Z-011` Préagrégations — agrégation à la requête (MetricAggregator)
- `Z-012` Reprocessing (pipeline) — voir domaine E

**Partiel ou code seul** (8)

- `Z-002` Contrats versionnés — COMPATIBILITY_MATRIX.md non mise à jour pour GAME_PROTOCOL 2 ; versions croisées (F6)
- `Z-004` Instrumentation native — aucune télémétrie client (FPS, réseau, matériel)
- `Z-008` Stockage des replays — fichiers locaux --replays, jamais collectés
- `Z-014` Sécurité — serveur non authentifié (MITM) ; replays non signés ; serveur officiel obsolète (F1)
- `Z-015` Permissions — aucun rôle d'administration
- `Z-024` Sauvegardes — PostgreSQL inexistant ; SQLite du site sans sauvegarde documentée
- `Z-025` Rollback — jamais exercé
- `Z-026` Documentation — dérives : status.md (cartes « primitives »), replay-format.md (chemins game-sim), COMPATIBILITY_MATRIX.md

**Implémenté sans aucun test** (1)

- `Z-008` Stockage des replays — fichiers locaux --replays, jamais collectés
