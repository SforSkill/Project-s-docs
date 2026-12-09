# Travail restant à faire

Cette branche (`to-do`) est la seule liste du travail restant de l'écosystème Project S. Tout ce qui n'est pas fait y est consigné ; rien n'est laissé seulement dans une conversation, un rapport final ou une description de PR.

## Convention

- **Où** : le fichier `TODO.md` de la branche `to-do` du dépôt Project-s-docs. La branche est permanente : c'est l'exception au modèle trunk-based, voir [docs/git-workflow.md](docs/git-workflow.md).
- **Quand** :
  - à la fin de chaque chantier, tout ce qui n'a pas été fait est ajouté ici, avec la raison et ce qui débloque ;
  - quand un point est fait, il est retiré dans le même mouvement, avec un lien vers la PR qui le livre.
- **Comment** :
  - commit direct sur `to-do`, en Conventional Commits (`docs(todo): …`) ;
  - jamais de PR vers `main`, jamais de fusion dans `main` ;
  - pour repartir de la dernière version des docs : `git merge origin/main` dans `to-do`.
- **Format d'une entrée** : ce qui reste, pourquoi ce n'est pas fait (bloqué, en attente de données, de décision ou de fusion), ce qui le débloque, et la source (PR, fichier, registre).
- **Liste globale** : les fonctionnalités absentes du [Master Feature Registry](https://github.com/SforSkill/Project-s-docs/tree/main/audit) restent suivies dans le registre (`audit/AUDIT_SUMMARY.md`). Ce fichier liste le travail concret qui reste, chantier par chantier.
- **Dépôt public** : pas de secrets, pas de mots de passe, pas d'extraits de dépôts privés.

## Phase 1/5, jeu, Core, matchmaking et infrastructure (état au 7 décembre 2026)

Journal : [docs/phase1/JOURNAL.md](https://github.com/SforSkill/Project-s-docs/blob/phase1/game-core-infra/docs/phase1/JOURNAL.md) (PR Project-s-docs#11).

### À fusionner et à publier (propriétaire)

- [ ] Project-s-protocol#5 (allocation, présence) → ps-core-protocol v0.2.0. Ensuite, retirer l'épinglage `rev = 4d437cd` du serveur et du Core.
- [ ] Project-s-simulation : taguer `ClientMsg::Authenticate` (5327d81, PR de release #17).
- [ ] Project-s-server#17 (tickets, lien Core) → v0.4.0 (PR de release #16).
- [ ] Project-s-docs#11, puis passer `releases/2026.12-alpha.1.toml` de `draft` à publiée, avec les tags.
- [x] Project-S#40 (le client transmet le ticket). Fusionnée en admin le 2026-12-08.
- [ ] Project-s-core : ouvrir au dépôt privé les secrets de l'App Release Please (« appId option is required »), comme pour lab et infra. C'est un changement de droits, à faire par le propriétaire.

### Core : non fait

- [ ] **PostgreSQL** : le Core tourne sur un journal JSONL à écrivain unique (ADR 0001 de Project-s-core). Le passage se fera quand la charge ou la haute disponibilité l'exigeront.
- [ ] **Instantanés du journal** : le démarrage rejoue tout le journal, et sa durée croît avec l'historique.
- [ ] **Limites de débit** dans le Core lui-même : aujourd'hui, elles ne sont qu'au reverse proxy (`docs/deployment.md` de Project-s-core).
- [ ] **Service `core` dans l'infra** (compose ou Kubernetes de Project-s-infra), avec réseau privé vers les serveurs de jeu : le lien serveur ↔ Core est en HTTP sans TLS.
- [ ] **Limites connues** de sécurité, listées dans `SECURITY.md` de Project-s-core (privé). À traiter avant l'ouverture au public.
- [ ] **RetireServer** : l'état le gère, mais aucune route de l'API ne l'expose.

### Client et site

- [ ] Le client parle au Core : code d'appareil, file, acceptation, ticket. Seul Project-S#40 (transmission du ticket) existe.
- [ ] Site : approbation du code d'appareil après la connexion Steam (`POST /v1/service/*`), classement public.
- [ ] X-P0-05 : avertissement sur /download livré dans Project-s-website#19 (à fusionner). Après X-P0-01, passer `OFFICIAL_SERVER_COMPATIBLE=true` sur le serveur du site.
- [ ] Le site signe encore ses propres tickets (`App\Core\TicketIssuer`, « until the Core exists ») : c'est une implémentation concurrente du Core. Il faut la retirer au profit du Core (`POST /v1/service/*`), dans la même tâche des deux côtés.

### Reste du périmètre de la phase 1

- [ ] Domaine A (jeu et moteur), domaine Y (environnement créatif), reste du domaine Z, benchmarks à 128 Hz.
- [ ] X-P1-05, X-P1-06.
- [ ] X-P2-01 : archive un dépôt. C'est une action destructive, à confirmer par le propriétaire.
- [ ] Smoke test `tools/smoke_core_server.py` en CI : il faut publier les binaires du Core (dépôt privé).

## Phase 2/5, Ultimate Analytics Engine (état au 7 décembre 2026)

### À fusionner et à publier

Fusionnées le 7 décembre 2026 : Project-s-simulation#16, Project-s-server#15, Project-s-analytics#7, Project-s-website#16 (déployé en production), Project-s-docs#9 et #10.
- [x] Project-S#40 (le client transmet le ticket signé) : CI verte, il ne manque que l'approbation demandée par la règle de `main`. À approuver ou à fusionner par un admin. Fusionnée en admin le 2026-12-08.
- [ ] Publier les versions : PR release-please ouvertes, Project-s-simulation#17 et Project-s-server#16 (et les suivantes, côté client et analytics), puis aligner les versions épinglées.
- [ ] Le client épingle le serveur et la simulation par commit (`da99491`, `5327d81`) : passer aux tags une fois les versions publiées.

### Déploiement (non fait, demande l'accès au serveur)

- [ ] Timer systemd de `ps-analyze ingest --config … run` sur le VPS.
- [ ] Mettre en place `CORE_TICKET_SEED` (site) et la clé `[core]` du serveur de jeu.
- [ ] Remplir `official_servers` dans la configuration d'ingestion : sans elle, aucun match n'entre dans la pool officielle.
- [ ] Pointer `MATCHES_PATH` du site sur le dossier de sortie de l'ingestion.
- [ ] Retraiter l'historique en production (`ingest reprocess --all`), qui écrit aussi les `features.json`.
- [ ] Décision : indexation du site en production (`SITE_INDEXABLE`, robots).
- [ ] À vérifier : le workflow *Game content* du site échouait depuis alpha.9 (capture vide), ce qui bloquait le contenu en 0.5.0.

### Données humaines

- [ ] **Rassembler au moins 200 matchs humains de test** pour valider les modèles win (xR, WPA, xC) et duel (xD). D'ici là, ils restent `experimental` : ils ont été ajustés sur des bots, et les données de bots ne valident jamais un modèle.
- [ ] **Recalibrer les seuils des règles** (TIS, DCA, pression, coach) sur ces matchs ; aucun n'est calibré aujourd'hui.
- [ ] **28 métriques en attente d'un modèle validé** (`needs_data`, calculées avec un modèle expérimental) :
  - duels : expected_wins, wins_above_expected, favorable_conversion, unfavorable_conversion, selection_quality, difficulty, execution_quality, lost_advantage_rate ;
  - clutch : expected_winrate, above_expected ;
  - impact : wpa, wpa_per_round, kill_value, kill_value_shared, death_cost, assist_value, objective_value, utility_value, high_leverage, positive_swing, negative_swing, low_impact_kill_rate, rounds_above_expected, opening_value, space_value, economic_value, team_enablement, contribution_above_expected.

### Bloqué par un système absent

Chaque point indique ce qui le débloque. Les métriques sont déclarées `planned` dans le registre de Project-s-analytics (`docs/metrics.md`).

- [ ] **Navmesh des cartes** (zones nommées, chemins). Débloque :
  - positions nommées, stratégies, statistiques par position dans la méta ;
  - crosshair : angle_readiness, relevant_angle_coverage ;
  - movement : path_efficiency, predictability ;
  - positioning : cover_availability, tradeability, overextension ;
  - space : created, secured, territory_progression ;
  - utility.smoke_coverage, decision.rotation_timing ;
  - adapt : position_diversity, predictability.
- [ ] **Information State complet** : orientation à chaque tick hors expositions, sons reçus. Débloque awareness.audio_cue_response, crosshair.unnecessary_movement et decision.rotation_timing.
- [ ] **Moteur de visibilité avec surface des hitboxes**. Débloque aim.min_hitbox_error, aim.angular_size, movement.peek_exposure, positioning.tradeability et utility.smoke_coverage.
- [ ] **Télémétrie client** (FPS, temps de trame, ping, pertes). Débloque technical.fps_p1_low, technical.frametime_p99, technical.ping et technical.packet_loss, ainsi que les facteurs techniques de l'analyse des morts.
- [ ] **Événements de communication structurée** (pings). Débloque teamplay.ping_accuracy.
- [ ] **Core : rangs, saisons, Elo**. Débloque :
  - la comparaison par rang ;
  - la méta par rang et par saison ;
  - les classements par rang ;
  - la variante de xR qui tient compte du niveau.
- [ ] **Système d'amis**. La comparaison entre amis n'existe pas, faute de liste d'amis. Une liste d'amis Steam demanderait une clé d'API et le consentement des joueurs.
- [ ] **Decision Regret** : il faut un modèle de transition du round, un contrefactuel limité à l'information du joueur, et des données humaines. Il renvoie « indéterminé » d'ici là.
- [ ] **Historique et données humaines** : progression.skill_growth (S-Growth existe côté site, mais n'est pas déclaré dans le registre d'analytics), progression.training_transfer, teamplay.synergy et economy.purchase_decision_quality.

### Améliorations identifiées, non bloquées

- [ ] **Coût des moteurs avancés** : 462 ms par match après l'index des expositions. Le reste n'est pas profilé (`ps-analyze costs`, Project-s-analytics `docs/costs.md`).
- [ ] **Matchs de bots sans date** : ceux enregistrés avant le 7 décembre 2026 ont `started_unix = 0`, d'où le mois « unknown » dans la méta de test. Les ré-enregistrer avec `record-bots`.
- [ ] **Agrégations de la méta** : elles sont reconstruites depuis tous les `match.json` à chaque passe. Les rendre incrémentales quand le volume le justifiera.
- [ ] **Branche à supprimer** : `exp/deterministic-math` dans Project-s-analytics.
- [ ] **Bugs visuels relevés le 4 décembre 2026**, à revérifier :
  - noms tronqués dans le panneau du replay ;
  - étiquettes qui se chevauchent en 2D ;
  - joueurs minuscules en 3D ;
  - titre « Replay 2D » en mode 3D ;
  - accords du coach.

### Phases suivantes

- [ ] **Phase 5** : widgets du Personal Hub pour les nouvelles métriques (radar, historique, méta).

## Phase 3/5, replay, Replay & Retry, coaching, Académie, Lab, ADN, rôles et arbre de compétences (état au 8 décembre 2026)

État tâche par tâche (BL-179 à BL-286) : [audit/PHASE3_STATUS.md](https://github.com/SforSkill/Project-s-docs/blob/docs/phase3-status/audit/PHASE3_STATUS.md) (Project-s-docs#12).

### Fusion (2026-12-08 : tout est fusionné)

- [x] Project-s-protocol#6 (fusionnée le 2026-12-08) (PSRP v2) → version, puis remplacer l'épinglage `rev = 89a6991` de la simulation et d'analytics par le tag.
- [x] Project-s-simulation#18 (fusionnée le 2026-12-08) (hash d'état natif, checkpoints, retry, branches, scénarios, ps-sim-wasm) → version. Les dépendants épinglent `rev = 56d68c9`.
- [x] Project-s-server#18 (fusionnée le 2026-12-08) (sessions retry, scenario et playback ; replays signés).
- [x] Project-S#41 (fusionnée en admin le 2026-12-08) (commandes `replay_play`, `replay_retry`, `takeover`, `scenario` ; options `--play-replay`, `--retry-replay`, `--play-scenario`). Le client épingle le serveur à `20a9334`.
- [x] Project-s-analytics#8 (fusionnée le 2026-12-08) (rôles, coach v1, arbre de compétences, entraînement, Lab, styles, Scenario Generator, signature).
- [x] Project-s-website#17 (fusionnée le 2026-12-08) (3D réel, replay exact, Académie, widgets skill_tree et training). Les tests PHP ne tournent qu'en CI.

### Déploiement (demande l'accès au serveur)

- [ ] Générer la clé de signature des replays sur le serveur de jeu (`--replay-signing-key`, fichier hors dépôt). Mettre sa clé publique dans `[ingest] replay_keys` d'analytics.
- [ ] Après la fusion d'analytics#8 : retraiter les matchs (`ingest reprocess --all`), pour que chaque match ait `intelligence.json` et `replay.psrp` (sinon le mode exact du site affiche une erreur).
- [ ] Fixture du site : elle a été enregistrée avec le contenu v0.5.0 et ne peut plus être réanalysée avec le contenu actuel. Ré-enregistrer `de_foundry-4bots-s3` (README des fixtures) pour qu'elle porte `intelligence.json` et `replay.psrp`.

### Non fait

- [ ] **Replay Studio** (BL-201 à BL-207, BL-211) : annotations, notes, marqueurs, tags, favoris, collections, playlists, clips, rétention. Il faut un stockage serveur (modèles et migrations Laravel), des droits de partage et une politique de rétention.
- [ ] **Export vidéo** (BL-209) et **highlights montés en clips** (BL-208) : rendu hors ligne du replay 3D (capture des images, encodage).
- [ ] **Partage d'une sélection** (BL-210) : aujourd'hui, seul le lien de moment existe (round, tick, joueur, vue, caméra).
- [ ] **Coach v1 sur le site** (BL-226, BL-228, BL-232, BL-233, BL-236) : `progress.rs` existe dans analytics, mais le site affiche encore le coach 0.1. Il faut l'écrire dans les sorties d'analyse (ou le calculer côté site depuis les lignes du joueur), puis l'afficher avec sa confiance.
- [ ] **Analyse des décisions** (BL-230), **assistant analytique** (BL-237), **requêtes en langage naturel → widget** (BL-238), **génération de tableaux de bord** (BL-239). Prévu : un analyseur en TypeScript qui produit des configurations de widgets compatibles avec HubQuery (sans LLM payant). Pas commencé.
- [ ] **Behaviour Simulation et variations** (BL-219, BL-220) : elles existent dans la simulation (#18), mais ni le client ni le site ne les proposent.
- [ ] **Lancement en un clic depuis le site** (BL-222) : gestionnaire d'URL du jeu (`project-s://`). Aujourd'hui, il faut télécharger le scénario et lancer la commande.
- [ ] **Interface du Lab** (BL-257 à BL-268) : `lab.rs` planifie et analyse (A/B, ABBA, blocs, washout, incertitude), mais il n'y a ni page ni stockage des sessions. Les comparaisons de réticules, résolutions, configurations et routines n'existent pas.
- [ ] **Classements de l'Académie** (BL-254) : les résultats restent dans le navigateur. Un classement demande un stockage serveur et une protection contre la triche (rejouer le `.psrp` de la tentative côté serveur).
- [ ] **Counter-strafe** (BL-246) : afficher dans le résultat le taux de tirs à l'arrêt, qui est disponible dans les tirs natifs (`speed`).
- [ ] **Arme tenue en 3D** (BL-192) : un modèle par arme ; aujourd'hui, l'AR-7 pour tous. **FOV réel des cônes** (BL-197).
- [ ] **Rôles, styles et comparaison par rôle sur le site** (BL-275 à BL-277) : `intelligence.json` est servi, mais pas encore affiché. **Synergie** (BL-274) : non faite.
- [ ] **Replays associés à l'arbre de compétences** (BL-284) : les `replay_tags` existent, il manque le lien vers les instants.

### Données humaines (phase 3)

- [ ] Familles de styles (BL-270 à BL-272) : il faut au moins 30 joueurs humains avec tous les axes classés. Les bots n'en tiennent jamais lieu.
- [ ] Calibrer les constantes des rôles (1100 u, 400 u, 25 et 60 s) et les seuils de l'arbre de compétences sur des matchs humains.
- [ ] Transfert de l'entraînement (BL-256) et progression réelle (BL-282) : il faut au moins 5 matchs avant et 5 après une période d'entraînement.

## Phase 4/5, Smart Lineup, repères, robustesse, vidéos, console et base de connaissances (état au 8 décembre 2026)

État tâche par tâche : `audit/PHASE4_STATUS.md` ; mesures, vidéos et limites : `audit/PHASE4_REPORT.md` (PR Project-s-docs, branche `docs/phase4-status`).

### À fusionner et à déployer (propriétaire)

- [ ] Project-s-simulation#19 (moteur, CLI `ps-lineup`, wasm). À fusionner en premier : le serveur et le client épinglent sa révision `81721f8`. Après la fusion, ré-épingler le serveur et le client sur le commit de `main`.
- [ ] Project-s-server#19 (commandes d’entraînement de la phase 4), puis déploiement : le serveur officiel est encore en protocole 1 (F1).
- [ ] Client Project-S (commandes `lineup_*`, liens `projet-s://`, `--capture-lineup`, `tools/lineup_render.py`) : PR Project-S#43.
- [ ] Project-s-analytics#9 (compétence `utility_lineups`), puis Project-s-website#18 (bibliothèque, Lineup Mastery, widget). Le site copie `skill-tree.json` d’analytics : les deux doivent être fusionnées ensemble.
- [ ] Site en production : migration `2026_12_08_000001_create_lineup_library`, variables `LINEUP_CLI` et `LINEUP_CONTENT` du worker, tâche planifiée `lineups:revalidate` après chaque publication de contenu.

### Bloqué ou en attente de données

- [ ] **Calibration humaine** (R-002, R-003, R-009, R-014, R-015, Q-024) : `calibrate` attend au moins 200 tentatives réelles. Débloqué par des sessions de reproduction (joueurs qui refont des lineups via `lineup_load` et notent leurs essais). D’ici là, tous les taux sont « simulés » et les seuils de difficulté et de maîtrise sont des hypothèses.
- [ ] **Bibliothèque d’équipe** (U-002) : le site n’a pas de domaine « équipes ». Débloqué par ce domaine (membres, rôles).
- [ ] **GPU de rendu** : sans GPU, une vidéo courte demande environ 10 min (2 à 3 s par image). Pour produire les vidéos de toute la bibliothèque, il faut un worker avec GPU ; le pipeline est prêt (`tools/lineup_render.py work`).

### Non fait

- [ ] **Coins trop ouverts** : le Crosshair Anchor Engine retient des « coins convexes » dont l’angle projeté est presque plat ; l’analyse d’image du rendu réel y voit une arête (Harris 0). Déclasser ou écarter ces coins (mesure : `PHASE4_REPORT.md`).
- [ ] **Tirages dans les murs** : pour un lineup collé à un coin, 138 tirages Monte Carlo sur 183 tombaient dans un mur et étaient exclus. Tirer la position dans l’espace libre.
- [ ] **Difficulté** : un lineup sauté a été classé « facile » ; revoir les poids de la difficulté estimée.
- [ ] **Vidéos** : bras et arme en vue subjective, modèle de grenade (aujourd’hui une sphère).
- [ ] **Cadrage des vidéos** : imposer une distance minimale (≈ 48 u) entre une caméra extérieure et les props (méthode à ajouter au trait `Sight` de `ps_lineup::video`, puis ré-épingler serveur et client).
- [ ] **Habillage** : la caisse d’habillage de de_foundry sous d71f933a76fcb33e est creuse alors que sa collision est pleine (Project-s-content).
- [ ] **Décalques** (Q-011) et **réglages graphiques** (Q-021) : non utilisés comme repères ; un seul FOV de jeu (Q-019).
- [ ] **Validation communautaire** structurée (U-016), **exercices guidés** dans l’Académie (U-023), mesure automatique des erreurs de placement et de visée en jeu (U-026, U-027), envoi automatique des tentatives depuis le jeu (U-024).
- [ ] **Course** dans le calculateur web (le moteur la calcule, l’interface propose immobile et sauté) et choix de la position dans une vue 3D du site (P-004).
- [ ] **Schéma d’URL** `projet-s://` : à enregistrer par l’installeur ou le launcher (T-022, T-023).

## Phase 5/5, site public, hub, équipes, esport, communauté, Game Intel, recherche, plateforme développeurs (état au 9 décembre 2026)

État tâche par tâche : `audit/PHASE5_STATUS.md` ; journal : `docs/phase5/JOURNAL.md` (branche `docs/phase5-status` de Project-s-docs). Rien n’est fusionné.

### À fusionner et à déployer (propriétaire)

- [ ] Project-s-simulation `feat/phase5-damage-op` (`Op::Damage` dans ps-sim-wasm) en premier, puis reconstruire le .wasm du site.
- [ ] Project-s-server `feat/phase5-heartbeat` (route `/heartbeat`), puis déploiement et `SITE_STATUS_SERVERS` sur le site.
- [ ] Project-S `fix/phase5-autotest-shots` (captures depuis l’entrée en jeu), puis une release client et le workflow Game content (X-P0-02).
- [ ] Project-s-website#20 (`feat/phase5-portal`) : la fusion de main déploie la production. Ensuite : migrations de la phase 5, planificateur (`challenges:refresh` horaire, purge des mesures d’audience), au moins un compte `is_admin` pour la modération.
- [ ] Régénérer le Master Feature Registry (`audit/tools/registry_data.py`) **après** les fusions : il décrit `main`, pas les branches.

### Décisions du propriétaire

- [ ] **SITE_INDEXABLE** reste à false. Avant de l’activer : `php artisan site:indexing --check` sur la production.
- [ ] **Intégrations communautaires** (C-029) : Discord ou forum, avec les comptes du propriétaire.

### Bloqué

- [ ] **Contenu 0.6.1** (C-030) : attend la release client qui contient le correctif des captures.

### Non fait

- [ ] **Onboarding** (C-016) : parcours d’accueil, FAQ, configuration recommandée.
- [ ] **Launcher** (C-012) et **mises à jour automatiques** (C-013) : dépôt client ; le launcher enregistrera aussi le schéma `projet-s://`.
- [ ] **Vidéos du vrai jeu** sur le site (C-004) : après X-P0-02.
- [ ] **Drill-down** (N-032) : d’un widget du hub vers les matchs qui composent la valeur.
- [ ] **SDK Rust** (X-009) : `tools/sdk/generate.mjs` produit TypeScript et Python seulement.
- [ ] **Outils de création de contenu** (V-027).
- [ ] **Tableau de bord des conversions** (C-028) : les événements sont comptés, `analytics:report` les liste ; pas encore de vue.
- [ ] Partiels : analyse collective des replays à plusieurs (V-017), suivi coach dans le temps (V-018), classement esport global (V-023).
- [ ] **Bibliothèque d’équipe** des lineups (U-002, phase 4) : le domaine équipes existe maintenant ; partager une collection de lineups avec une équipe.
