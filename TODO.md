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
- **Liste globale** : les fonctionnalités absentes du [Master Feature Registry](https://github.com/SforSkill/Project-s-docs/tree/audit/master-feature-registry-2026-12-07/audit) restent suivies dans le registre (`audit/AUDIT_SUMMARY.md`). Ce fichier liste le travail concret qui reste, chantier par chantier.
- **Dépôt public** : pas de secrets, pas de mots de passe, pas d'extraits de dépôts privés.

## Phase 2/5, Ultimate Analytics Engine (état au 7 décembre 2026)

### À fusionner et à publier

Toutes ces PR sont des brouillons ; aucune n'est fusionnée.
- [ ] Ordre de fusion : simulation#16 → server#15 et Project-S#40 → analytics#7 → website#16.
  - Project-s-simulation#16 : `ClientMsg::Authenticate`, ticket signé du Core.
  - Project-s-server#15 : tickets vérifiés, identités écrites à côté du replay.
  - Project-S#40 : le client transmet le ticket de connexion.
  - Project-s-analytics#7 : analytics v4 (312 métriques, ingestion, modèles, méta, feature store).
  - Project-s-website#16 : identité, ingestion, méta, profils, timeline.
- [ ] Project-s-docs#9 : registre de l'audit et fait F10.
- [ ] Taguer chaque dépôt après fusion (release-please), puis aligner les versions.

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

- [ ] **Phase 3** : Replay & Retry. L'interface de la regret analysis est à coordonner avec `whatif.rs`.
- [ ] **Phase 5** : widgets du Personal Hub pour les nouvelles métriques (radar, historique, méta).
