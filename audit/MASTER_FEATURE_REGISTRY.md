# Master Feature Registry (07/12/2026)

Fichier généré par `python audit/tools/build_registry.py` : ne pas éditer à la main. Statuts et preuves : `audit/tools/registry_data.py`. Synthèse : [AUDIT_SUMMARY.md](AUDIT_SUMMARY.md).

## Lecture

- **Statut principal** : un des 15 statuts imposés. Il dit l'étape la plus haute atteinte *honnêtement* : une fonctionnalité `DEPLOYED` n'est pas pour autant correcte, une fonctionnalité `TESTED` n'est pas déployée.
- **Niveaux indépendants** (colonne `IGTDV`) : implémentation (0 aucune, 1 partielle, 2 complète), intégration (0, 1, 2 de bout en bout), tests (0, 1 unitaires, 2 intégration/e2e/fidélité), déploiement (0, R release publiée, F front en production **sans données réelles**, P production avec données), validation (0, 1 exécution réelle avec bots, 2 humains ou production).
- **Granularité** : `requirement` (inventaire, vérifié ligne par ligne), `metric` (une ligne du catalogue), `section` (exigence atomique d'un cahier qui hérite du statut de sa section ; à affiner en phase 2).
- **Faits F1–F9** : constats cités par beaucoup de lignes.

| Fait | Constat |
|---|---|
| F1 | Serveur officiel (VPS de prod, unité systemd project-s-server@duel1) : binaire 0.2.0-alpha.1 du 28/11/2026, contenu v0.2.0, GAME_PROTOCOL 1. Le client publié v0.1.0-alpha.10 est en GAME_PROTOCOL 2 (simulation v0.5.0) avec le contenu v0.6.1 : Project-s-server server.rs:400 refuse la connexion (protocole ou empreinte différents). |
| F2 | Production du site = commit ccb1ea9 de Project-s-website (job deploy du CI vert du 04/12/2026), qui est aussi la tête de main. |
| F3 | Production : /en/stats renvoie matches=[] et example=null ; aucun match analysé sur le serveur du site. Aucun dépôt n'écrit de Steam ID dans les replays (0 occurrence de « steam » dans client, serveur, simulation, protocole, analytics). Aucun pipeline replay → ps-analyze → site : MATCHES_PATH est alimenté à la main. |
| F4 | Workflow « Game content » du site en échec pour v0.1.0-alpha.9 et alpha.10 (issues #14, #15) : capture « redline-vue-fps : no usable image ». Le site reste sur le contenu 0.5.0 (de_kovna absente, /en/maps/de_kovna → 404). |
| F5 | robots.txt de production : « Disallow: / » ; meta robots « noindex, follow » (SITE_INDEXABLE=false, config/site.php:31). |
| F6 | Versions croisées : client et serveur sur simulation v0.5.0 ; analytics sur v0.4.0 ; lab sur v0.3.1 et serveur v0.2.0 ; .wasm du site compilé depuis 444ec40 (non taggé) avec le contenu 0.5.0. |
| F7 | Audit du 07/12 (avant la phase 1) : le Core (comptes, sessions, matchmaking, classement) n'existe pas : docs/planned/core.md. ps-core-protocol (446 lignes, 9 modules de types) n'a aucun consommateur hors de ses propres tests. |
| F8 | Aucun joueur humain, aucun match humain enregistré pour l'analyse : tous les tests et fixtures sont des matchs de bots. |
| F9 | Registre de métriques (Project-s-analytics registry.rs, catalogue v3) : 170 métriques, 82 tested, 11 experimental, 77 planned. |
| F10 | Phase 2 (mise à jour du 07/12/2026, PR brouillon non fusionnées : analytics#7, website#16, server#15, Project-S#40) : analyse v4, 251 métriques (82 tested, 113 experimental, 22 needs_data, 34 planned) ; moteurs aim.rs, duel.rs, winprob.rs, info.rs, tactics.rs, models.rs, meta.rs ; tests tests/advanced.rs ; ingestion de bout en bout et retraitement 24/24 sur 24 matchs de bots simulés ; modèles win/duel experimental (bots). Rien n'est déployé. Suite (même jour) : 312 métriques (283 calculées), feature store, coût par famille, scores par cohorte, TIS v2, xD/WPA complétés, pression, comparaison historique ; avant : 301 métriques (270 calculées), sous-scores S-* (scores.rs), timeline annotée, méta étendue (rôles, versions, équilibrage, explorateur, classement), profils (radar, records, S-Consistency, S-Growth, comparaison). |
| F11 | Phase 1 (07/12/2026, rien n'est fusionné ni déployé) : SforSkill/Project-s-core (privé, main 49d7f4d) : service HTTP ps-core-server, état journalisé JSONL, tickets Ed25519, crate ps-orchestrator ; 22 tests d'acceptance (crates/ps-core/tests/acceptance.rs), 4 tests HTTP, comparatif de classement (rating_compare.rs). Serveur de jeu : Project-s-server#17 (vérification des tickets, lien Core). Protocole : Project-s-protocol#5 (Allocation, PresenceReport). Smoke test Core <-> serveur : Project-s-docs tools/smoke_core_server.py, SMOKE OK. Aucun client ne parle encore au Core (Project-S#40 transmet seulement le ticket). |

## Sources

| Préfixe | Source | Exigences |
|---|---|---:|
| INV | Inventaire de l'audit du 07/12/2026 (domaines A–Z) | 636 |
| MP | MASTER PLAN — Website, Analytics, Replay & Competitive Ecosystem (04/12/2026) | 1642 |
| UA | ULTIMATE ANALYTICS ENGINE, Statistical Intelligence & Personal Hub (04/12/2026) | 1897 |
| VU | Visual Upgrade, Asset Integration, Animations & Competitive Maps (30/11/2026) | 439 |
| AL | ADVANCED INTELLIGENCE, REPLAY & SMART LINEUP ENGINE (cahier n° 2, matrice docs/audit) | 1233 |
| MET | Catalogue de métriques de Project-s-analytics (catalogue v1, analyse v3) | 170 |

Cahiers introuvables sur les machines et dépôts accessibles : « Ultimate Post-Implementation Audit, Validation & Completion », « Master Feature Registry » (cahier), spécifications d'origine du moteur, du gameplay, du gunplay et du matchmaking. Le cahier n° 2 n'est pas sur ce poste : ses 1 233 exigences viennent de `docs/audit/requirements-matrix.csv`.

## Inventaire par domaine (statuts vérifiés ligne par ligne)

| Domaine | Exigences | Implémentées | Intégrées | Testées | Déployées | Validées | Manquantes |
|---|---:|---:|---:|---:|---:|---:|---:|
| A — Jeu et moteur | 33 | 32 | 24 | 33 | 33 | 0 | 0 |
| B — Netcode et matchmaking | 30 | 28 | 8 | 29 | 10 | 0 | 1 |
| C — Site officiel | 31 | 20 | 16 | 21 | 22 | 0 | 8 |
| D — Ultimate Analytics Engine | 31 | 26 | 17 | 29 | 0 | 0 | 2 |
| E — Algorithmes propriétaires | 36 | 30 | 17 | 34 | 0 | 0 | 2 |
| F — Scores et modèles | 22 | 21 | 20 | 22 | 0 | 0 | 0 |
| G — Profils et analyses des matchs | 18 | 16 | 15 | 18 | 0 | 0 | 0 |
| H — Replays | 34 | 11 | 6 | 11 | 3 | 0 | 17 |
| I — Replay & Retry | 13 | 5 | 3 | 4 | 0 | 0 | 7 |
| J — Coaching | 14 | 1 | 1 | 5 | 0 | 0 | 8 |
| K — Academy | 17 | 0 | 0 | 4 | 3 | 0 | 12 |
| L — Project S Lab | 12 | 4 | 0 | 4 | 0 | 0 | 7 |
| M — Player DNA, Role Intelligence et Skill Tree | 18 | 3 | 0 | 8 | 0 | 0 | 8 |
| N — Personal Hub | 54 | 45 | 39 | 46 | 0 | 0 | 7 |
| O — Meta Analytics | 16 | 13 | 11 | 13 | 0 | 0 | 1 |
| P — Smart Lineup Engine | 33 | 26 | 24 | 28 | 28 | 0 | 5 |
| Q — Smart Landmark Engine | 24 | 6 | 3 | 13 | 13 | 0 | 11 |
| R — Robustness Engine | 15 | 9 | 5 | 9 | 9 | 0 | 3 |
| S — Vidéos automatiques des stuffs | 24 | 1 | 0 | 2 | 3 | 0 | 21 |
| T — Console et intégration native | 27 | 8 | 9 | 12 | 11 | 0 | 15 |
| U — Lineup Knowledge Base et Lineup Mastery | 30 | 4 | 1 | 4 | 2 | 0 | 24 |
| V — Teams, Scouting et Esport | 27 | 0 | 0 | 1 | 0 | 0 | 26 |
| W — Game Intel et recherche globale | 17 | 4 | 3 | 8 | 8 | 0 | 9 |
| X — Developer Platform | 14 | 1 | 0 | 1 | 1 | 0 | 13 |
| Y — Environnement créatif | 18 | 14 | 4 | 15 | 4 | 0 | 3 |
| Z — Architecture et qualité technique | 26 | 17 | 12 | 20 | 21 | 0 | 5 |
| **Total** | **634** | **345** | **238** | **394** | **171** | **0** | **215** |

| Statut | Exigences |
|---|---:|
| ABSENT | 215 |
| PARTIAL | 90 |
| CODE_ONLY | 5 |
| API_READY | 17 |
| FRONTEND_READY | 10 |
| INTEGRATED | 7 |
| TESTED | 107 |
| DEPLOYED | 94 |
| EXPERIMENTAL | 61 |
| DATA_REQUIRED | 24 |
| BLOCKED | 4 |
| NOT_APPLICABLE | 2 |

### A — Jeu et moteur

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| A-001 | Moteur Rust (client Bevy + crates de simulation) | DEPLOYED | `222R1` | client, sim, engine | Project-S crates/ps-client (16 064 lignes Rust), release v0.1.0-alpha.10 ; ADR 0001-rust-bevy ; CI verte 06/12 (3ca60e2) | client Linux construit en CI, jamais lancé par un humain | P3 |
| A-002 | Simulation déterministe | DEPLOYED | `222R1` | sim, protocol | ps_types::DetMath (protocol#3) ; ps-sim-net tests replay ; goldens analytics recalculés avec DetMath | serveur officiel antérieur à DetMath (F1) | P3 |
| A-003 | Simulation 128 Hz | DEPLOYED | `222P1` | server, sim | tick_rate=128 ; « 0 tick en retard en conteneur » (VALIDATION_REPORT.md) | serveur officiel en version obsolète (F1) | P3 |
| A-004 | Physique | DEPLOYED | `222R1` | sim | ps-physics (world.rs, brush.rs, material.rs) | — | P3 |
| A-005 | Collisions | DEPLOYED | `222R1` | sim | ps-physics brush.rs ; ADR 0002-collision ; test lob_over_the_wall_lands_behind_it | correspondance mesh visuel / collision non vérifiée automatiquement sur les cartes GLB | P3 |
| A-006 | Hitboxes | DEPLOYED | `222R1` | sim, client | ps-hitreg ; client character/hitbox_fit.rs | cohérence hitbox / modèle visuel non mesurée par un test | P3 |
| A-007 | Animations | DEPLOYED | `221R1` | engine, content, client | ps-engine-character anim.rs, clip.rs ; clips UAL retargetés (content#8, engine#2) | foot sliding et cadence non mesurés | P3 |
| A-008 | Rendu 3D | DEPLOYED | `221R1` | client | ps-client world.rs, dressing.rs, sky.rs ; autotest 229,7 FPS moyen sur ps_citadel (page Technologie) | mesures en CI seulement, pas de matrice GPU | P3 |
| A-009 | Textures et matériaux | DEPLOYED | `211R1` | client, content | ps-client textures.rs ; assets CC0 (ASSET_SOURCES) | palette de matériaux commune partielle ; aucun test | P3 |
| A-010 | Gunplay (tir, dispersion en mouvement, dégâts) | DEPLOYED | `222R1` | sim | ps-weapons damage.rs, spread.rs, controller.rs | — | P3 |
| A-011 | Recoil déterministe | DEPLOYED | `222R1` | sim | ps-weapons lib.rs « No random recoil » ; récupération exp.+lin. (sim#2) | calibrage « au ressenti » (weapons.toml) | P3 |
| A-012 | Patterns d'armes | DEPLOYED | `222P1` | content, website | recoil_pattern par arme (content) ; RecoilPattern sur /arsenal | — | P3 |
| A-013 | Counter-strafe | DEPLOYED | `222R1` | sim | ps-movement ; docs/movement.md (modes buffered et source) | — | P3 |
| A-014 | Déplacements (air strafe, marches, pentes, accroupi) | DEPLOYED | `222R1` | sim | ps-movement controller.rs | — | P3 |
| A-015 | Armes (couteau, pistolet, SMG, fusil, 2 fusils de précision) | DEPLOYED | `222R1` | sim, content | ps-weapons defs.rs ; content weapons.toml | — | P3 |
| A-016 | Grenades (flash, fumigène, molotov, HE) | DEPLOYED | `211R1` | sim | ps-sim grenades.rs, smoke.rs (ADR 0004) | flash et molotov sans test dédié ; les bots ne lancent pas de grenades | P3 |
| A-017 | Équipements (gilet, casque, kit) | DEPLOYED | `222R1` | sim | ps-rules ; prix [equipment] du contenu | — | P3 |
| A-018 | Économie (récompenses, bonus de défaite, achats) | DEPLOYED | `222R1` | sim | ps-rules ; menu d'achat | — | P3 |
| A-019 | Mode compétitif 5v5 | DEPLOYED | `222R1` | sim, client | ps-rules Mode ; 1 humain + 9 bots validé (Project-S docs/status.md) | jamais joué à 10 humains (F8) | P3 |
| A-020 | Pose et désamorçage | DEPLOYED | `222R1` | sim | test bomb_plant_and_defuse | — | P3 |
| A-021 | Gestion des rounds | DEPLOYED | `222R1` | sim | ps-rules | — | P3 |
| A-022 | Prolongations (MR15/MR12/MR16 + OT) | DEPLOYED | `211R0` | sim | ps-rules | aucun match complet joué ; pas de test bout en bout des prolongations | P3 |
| A-023 | Personnages liquides stylisés | DEPLOYED | `221R1` | engine, client | ps-engine-character liquid.rs ; ADR 0005 ; client#37 | pas observé en multijoueur humain | P3 |
| A-024 | Maps compétitives (de_foundry, de_kovna, ps_citadel) | DEPLOYED | `221R1` | content, client | Project-s-content v0.6.1 (de_kovna, content#14) | Foundry : spawns adverses en vue directe à 2400 u, 34 nœuds < 56 u de dégagement (studio docs/bilan.md) ; aucun playtest humain ; de_kovna absente du site (F4) | P3 |
| A-025 | Maps d'entraînement (aim_redline_ps, ps_aim_duel, ps_duel_lab, ps_training_lab) | DEPLOYED | `221R1` | content | Project-s-content maps/ | — | P3 |
| A-026 | Direction artistique semi-réaliste | PARTIAL | `111R0` | content, engine | DA documentée hybride SUPERHOT/Splatoon (ADR 0005) ; assets CC0 Kenney/Quaternius | contradiction « semi-réaliste » (demande) / DA stylisée (décision) : arbitrage requis | P2 |
| A-027 | Gestion et versionnement des assets | DEPLOYED | `222R1` | content | manifeste d'intégrité, GameData::fingerprint, ASSET_SOURCES, releases v0.1.0→v0.6.1 | — | P3 |
| A-028 | Commandes de console | DEPLOYED | `221R1` | client | console/commands.rs (≈50 commandes et cvars), console/tests.rs | commandes d'entraînement : domaine T | P3 |
| A-029 | Bots (navigation, achats, objectifs) | DEPLOYED | `211R1` | sim | ps-sim bots/ (perception, aim, team) | pas de grenades, pas de tactique d'équipe | P3 |
| A-030 | Viewmodel et armes texturées | DEPLOYED | `211R1` | client | character/weapon_glb.rs (client#33) | — | P3 |
| A-031 | Sons enregistrés et réglages audio | DEPLOYED | `211R1` | client | audio.rs ; assets/sounds/SOURCES.md | son positionnel non vérifié | P3 |
| A-032 | Ragdoll | DEPLOYED | `201R0` | client | character/ragdoll.rs (client#33) | aucun test | P3 |
| A-033 | Client Linux | EXPERIMENTAL | `201R1` | client | archive Linux publiée ; lancée par le workflow de captures du site | jamais lancée par un humain | P2 |

### B — Netcode et matchmaking

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| B-001 | Serveurs autoritatifs | TESTED | `222R1` | server | Project-s-server v0.3.0 (release + image ghcr.io) ; 10 tests | la production officielle tourne une version incompatible avec le client publié (F1) | P0 |
| B-002 | Prédiction client | DEPLOYED | `222R1` | sim, client | ps-sim-net predict.rs | — | P3 |
| B-003 | Réconciliation | DEPLOYED | `221R1` | sim, client | ps-sim-net predict.rs | — | P3 |
| B-004 | Interpolation / extrapolation bornée | DEPLOYED | `221R1` | client | ps-netclient | validée en laboratoire seulement | P3 |
| B-005 | Lag compensation | DEPLOYED | `222R1` | sim, server | ps-hitreg (rembobinage borné) | — | P3 |
| B-006 | Gestion du jitter | DEPLOYED | `211R1` | client, lab | ps-netclient ; Project-s-lab netlab | — | P3 |
| B-007 | Gestion des pertes de paquets | DEPLOYED | `211R1` | netcode, lab | ps-transport linksim.rs ; 60 exécutions du labo réseau | variantes B et C non départagées | P3 |
| B-008 | Échange sécurisé des clés (UDP chiffré) | DEPLOYED | `222R1` | netcode | ps-transport crypto.rs ; curve25519-dalek 5.1.0 (RUSTSEC-2026-0620 corrigé) | serveur non authentifié par clé longue durée : MITM possible (server docs/security.md) | P1 |
| B-009 | Authentification des joueurs | API_READY | `21200` | core, server | F11 ; code d'appareil (jeu <-> navigateur), POST /v1/service/login pour le site (Steam OpenID), refresh tokens à rotation et détection de réutilisation ; tests device_flow_links_the_game_to_a_browser_session, stolen_refresh_token_revokes_the_session | le client ne s'authentifie pas encore auprès du Core ; site non relié | P1 |
| B-010 | Sessions de jeu (tickets) | API_READY | `21200` | core, server, protocol | F11 ; émis par le Core (Ed25519), vérifiés par le serveur (signature, serveur, match, équipe, expiration, ticket le plus récent seul) ; test official_match_follows_the_core_allocation | client : Project-S#40 non fusionnée ; aucune partie de bout en bout avec un vrai client | P1 |
| B-011 | Reconnexion | API_READY | `21200` | core, server, client | F11 ; le Core garde la place du joueur et délivre un nouveau ticket ; le serveur signale départ et retour (PresenceReport) ; client : commandes reconnect/retry | le client ne redemande pas de ticket au Core | P2 |
| B-012 | Restauration des sessions | API_READY | `21200` | core | F11 ; sessions et refresh tokens rejoués depuis le journal ; tests restart_replays_without_duplicates, refresh_reuse_revocation_survives_restart | pas de client | P2 |
| B-013 | Files d'attente | API_READY | `21200` | core, protocol | F11 ; POST/DELETE /v1/queue, entrées bornées, refus INCOMPATIBLE_VERSION ; test queue_input_is_bounded ; smoke test | pas de client | P1 |
| B-014 | Matchmaking | API_READY | `21200` | core | F11 ; matchmaking.rs (mode, région, ping, cartes communes, élargissement progressif), confirmation et ready check ; docs/matchmaking.md ; test full_player_journey | aucun joueur réel, paramètres non calibrés | P1 |
| B-015 | Algorithme d'équilibrage des équipes | API_READY | `21200` | core | F11 ; balance.rs (groupes indivisibles, écart minimal entre équipes) ; docs/matchmaking.md | non calibré sur des joueurs réels | P1 |
| B-016 | MMR | API_READY | `21200` | core | F11 ; rating.rs Weng–Lin (μ, σ) ; docs/rating.md ; comparatif rating_compare.rs | pas de données réelles | P1 |
| B-017 | Elo | NOT_APPLICABLE | `20200` | core | F11 ; Elo comparé puis écarté au profit de Weng–Lin (docs/rating.md, rating_compare.rs) | — | P1 |
| B-018 | Rangs | API_READY | `21200` | core | F11 ; rating.rs (rang dérivé de l'estimation prudente) | pas d'affichage client ni site | P2 |
| B-019 | Saisons | API_READY | `21200` | core | F11 ; saisons dans state.rs et l'API | invalidation d'un match d'une saison précédente non gérée | P3 |
| B-020 | Classements | API_READY | `21200` | core | F11 ; GET /v1/leaderboard ; test invalidation_restores_ratings | pas de cache ; site non relié | P2 |
| B-021 | Groupes de joueurs (party) | API_READY | `21200` | core, protocol | F11 ; invitations (16 au plus), chef de groupe ; test party_premade_queues_together | pas de client | P2 |
| B-022 | Premades | API_READY | `21200` | core | F11 ; groupe mis en file ensemble, équipe indivisible ; test party_premade_queues_together | — | P3 |
| B-023 | Allocation des serveurs | API_READY | `21200` | core, server, protocol | F11 ; ps-orchestrator (placement idempotent, compatibilité des versions), allocation dans la réponse au heartbeat ; tests outdated_server_is_never_allocated, lost_server_aborts_and_frees_players ; smoke test | Agones non intégré ; pas de démarrage d'instances | P2 |
| B-024 | Gestion des abandons | API_READY | `21200` | core, server | F11 ; abandon signalé par le serveur, délai de pénalité, perte adoucie pour les coéquipiers ; test abandon_cooldown_and_softened_loss | — | P2 |
| B-025 | Annulation des matchs | API_READY | `21200` | core | F11 ; refus ou ready check manqué : remise en file et pénalité ; serveur perdu : match interrompu ; tests ready_check_failure_requeues_and_penalizes, lost_server_aborts_and_frees_players | — | P2 |
| B-026 | Validation des résultats | API_READY | `21200` | core, server, protocol | F11 ; résultat accepté seulement du serveur alloué, pour un match en cours, une seule fois ; test no_score_before_the_match_starts | résultat non signé par le serveur (secret partagé seulement) | P1 |
| B-027 | Protection contre le boosting | PARTIAL | `21100` | core | F11 ; écart de niveau borné dans un groupe classé (matchmaking.rs), signal de rencontres répétées (state.rs) | ni revue automatique ni sanction | P3 |
| B-028 | Intégrité compétitive (anti-triche, sanctions) | PARTIAL | `11200` | core, server, protocol | autorité serveur ; ps-visibility ; F11 sanctions hiérarchisées et journal d'audit (tests ban_revokes_sessions_and_blocks_tickets, moderator_cannot_sanction_staff_or_lift_admin_sanctions) | aucun anti-triche client (docs/planned/anticheat.md) | P2 |
| B-029 | Visibilité prédictive (anti-wallhack serveur) | DEPLOYED | `222R1` | server | crate ps-visibility | — | P3 |
| B-030 | API d'administration du serveur | DEPLOYED | `222P1` | server | /health, /metrics, /status, /command ; jeton Bearer temps constant ; tests 401 | — | P3 |
| B-031 | Liste de serveurs | ABSENT | `00000` | — | Project-S status.md, limite 6 | — | P2 |

### C — Site officiel

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| C-001 | Refonte graphique | DEPLOYED | `222P1` | website | docs/DESIGN_SYSTEM.md, UI_GUIDELINES.md ; production (F2) | — | P3 |
| C-002 | Navigation cohérente | DEPLOYED | `222P1` | website | en-tête : Gameplay, Arsenal, Lineups, Maps, Statistiques, Technologie, Développement, Roadmap, Communauté, Téléchargement, Espace joueur | lien legacy /en/player (301) dans le HTML ; /en/app/stats → 404 | P3 |
| C-003 | Présentation du gameplay | DEPLOYED | `222P1` | website | /en/gameplay | — | P3 |
| C-004 | Vidéos du véritable jeu | ABSENT | `00000` | website | aucune vidéo servie ; captures CI seulement (website#3) | — | P2 |
| C-005 | Arsenal | DEPLOYED | `222P1` | website, content | /en/arsenal : WeaponCompare, RecoilPattern, WallbangCalculator | données du contenu 0.5.0 (F4) | P3 |
| C-006 | Maps | DEPLOYED | `212P1` | website, content | /en/maps et /en/maps/{id} (6 cartes), plan MapPlan | de_kovna absente (F4) | P1 |
| C-007 | Technologies | DEPLOYED | `222P1` | website | /en/technology : mesures autotest, labo réseau | — | P3 |
| C-008 | Roadmap | DEPLOYED | `221P1` | website | /en/roadmap : statuts sans dates | statuts tenus à la main, non reliés à ce registre | P3 |
| C-009 | Devlogs | DEPLOYED | `222P1` | website | 3 articles FR/EN | dernier du 01/12 ; rien sur analytics, lineups, replays | P3 |
| C-010 | Changelog | DEPLOYED | `211P1` | website | notes de la dernière release (API GitHub) | pas de page d'historique | P3 |
| C-011 | Téléchargement | DEPLOYED | `222P1` | website | /en/download : client alpha.10 Windows/Linux, SHA-256, serveur v0.3.0 | aucun avertissement d'incompatibilité avec le serveur officiel (F1) | P0 |
| C-012 | Launcher | ABSENT | `00000` | — | docs/planned/launcher.md | — | P2 |
| C-013 | Mises à jour automatiques du jeu | ABSENT | `00000` | client | aucun mécanisme | — | P2 |
| C-014 | Statut des serveurs | ABSENT | `00000` | website | aucune route (routes/web.php) | — | P2 |
| C-015 | Nombre de joueurs | ABSENT | `00000` | website | — | — | P3 |
| C-016 | Onboarding | PARTIAL | `111P1` | website, client | instructions de /download ; QUICKSTART.md | pas de parcours guidé | P2 |
| C-017 | FR/EN | DEPLOYED | `222P1` | website | lang/en, lang/fr ; TranslationsParityTest | — | P3 |
| C-018 | Thèmes (clair/sombre) | ABSENT | `00000` | website | aucun sélecteur dans components/layout | — | P3 |
| C-019 | Responsive | DEPLOYED | `222P1` | website | menu mobile ; e2e site.spec.ts | pas de mesure Lighthouse publiée | P3 |
| C-020 | SEO technique (meta, canonical, hreflang) | DEPLOYED | `222P0` | website | app/Seo/Seo.php ; canonical et hreflang en production | désactivé par la configuration (F5) | P1 |
| C-021 | Sitemap | DEPLOYED | `222P0` | website | /sitemap.xml : 52 URL | publié alors que robots.txt interdit tout (F5) ; sans /stats ni de_kovna | P2 |
| C-022 | Robots.txt | DEPLOYED | `222P0` | website | SitemapController::robots | « Disallow: / » en production (F5) : décision à confirmer | P1 |
| C-023 | Données structurées | DEPLOYED | `211P1` | website | JSON-LD Organization, WebSite, VideoGame | pas de test de validation schema.org | P3 |
| C-024 | Open Graph | DEPLOYED | `211P1` | website | og:* et twitter:* | une seule image par défaut pour toutes les pages | P3 |
| C-025 | Pages indexables | BLOCKED | `220P0` | website | F5 | décision : SITE_INDEXABLE=true | P1 |
| C-026 | Partage des performances | PARTIAL | `110F0` | website | profil public opt-in /players/{steamId} | aucune donnée (F3) ; pas d'image de partage | P2 |
| C-027 | Analytics respectueux de la vie privée | ABSENT | `00000` | website | aucun outil (Plausible, Umami, Matomo) | — | P2 |
| C-028 | Suivi des conversions | ABSENT | `00000` | website | — | dépend de l'analytics du site | P3 |
| C-029 | Intégrations communautaires | PARTIAL | `111P1` | website | /en/community : GitHub uniquement | ni Discord ni forum | P3 |
| C-030 | Automatisation des contenus (release → site) | PARTIAL | `221P1` | website | game-content.yml, captures CI (website#3), ProjectFeed | bloquée depuis alpha.9 (F4) | P0 |
| C-031 | En-têtes de sécurité (CSP nonce, HSTS, frame-ancestors) | DEPLOYED | `222P1` | website | réponse de production ; SecurityHeaders.php ; SeoAndSecurityTest | — | P3 |

### D — Ultimate Analytics Engine

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| D-001 | Statistiques générales (K, D, A, ADR, KAST, HS %, K/D, survie, MVP) | TESTED | `221F1` | analytics, website | general 24/24 tested (F9) ; recalcul indépendant de 36 valeurs sur la fixture, 0 écart (evidence/independent-recompute-fixture.txt) | aucune donnée réelle en production (F3) | P0 |
| D-002 | Aim — précision (premier tir, tête, précision) | TESTED | `221F1` | analytics | aim/precision 5 tested, 2 planned | — | P1 |
| D-003 | Acquisition (réaction, temps jusqu'aux dégâts) | EXPERIMENTAL | `222F1` | analytics | F10 ; aim.rs engagements, médiane de Kaplan–Meier (temps censurés) | seuils non calibrés (F8) | P1 |
| D-004 | Flick | EXPERIMENTAL | `22201` | analytics, website | F10 ; aim::flicks (300/60 °/s), dépassement/arrêt court ; tests aim::tests | seuils non calibrés (F8) | P1 |
| D-005 | Tracking | EXPERIMENTAL | `22201` | analytics | F10 ; aim::tracking (retard par décalage optimal, micro-ajustements) | seuils non calibrés (F8) | P1 |
| D-006 | Crosshair Placement | EXPERIMENTAL | `211F1` | analytics | crosshair : 4 tested, 3 experimental, 3 planned | pré-visée sans modèle de visibilité complet | P1 |
| D-007 | Recoil | EXPERIMENTAL | `222F1` | analytics | F10 ; aim::shot_errors, sprays : compensation, vertical/horizontal, surcompensation, transferts | — | P2 |
| D-008 | Movement | TESTED | `221F1` | analytics | movement : 12 tested, 1 experimental, 4 planned | peek et routes non mesurés | P1 |
| D-009 | Positioning | EXPERIMENTAL | `11101` | analytics | F10 ; isolement, exposition multiple, espacement (positioning.nearest_teammate_distance), hauteur | pas de zones nommées (navmesh) | P2 |
| D-010 | Duel Efficiency | DATA_REQUIRED | `222F1` | analytics, website | F10 ; duel.rs (duels, matrice), xD/DAE avec modèle duel | modèle experimental : 200 matchs humains requis (F8) | P1 |
| D-011 | Opening | TESTED | `221F1` | analytics | opening/entry 4 tested | — | P1 |
| D-012 | Trading | EXPERIMENTAL | `222F1` | analytics | F10 ; réaction à l'échange censurée, faisabilité par ligne de vue | — | P2 |
| D-013 | Utility | TESTED | `211F1` | analytics | utility : 7 tested, 3 planned | fumée : aucune métrique calculée | P1 |
| D-014 | Economy | TESTED | `211F1` | analytics | economy : 7 tested, 2 planned ; correctif money_spent=0 (analytics#2) | — | P1 |
| D-015 | Clutch | DATA_REQUIRED | `222F1` | analytics | F10 ; xC ; deltas de pression visée/mouvement/décision (sans modèle, joueur comparé à lui-même) | modèle win experimental (F8) | P1 |
| D-016 | Game Sense | EXPERIMENTAL | `21201` | analytics | F10 ; info.rs (vu, mémoire 3 s, équipe 2 s, son) | hypothèse d'information partagée non vérifiable | P2 |
| D-017 | Decision Making | DATA_REQUIRED | `11101` | analytics | F10 ; menaces ignorées, décisions évaluées par modèle limité ; Decision Regret « indéterminé » sans données | contrefactuel joueur non branché (F8) | P2 |
| D-018 | Awareness | EXPERIMENTAL | `21201` | analytics | F10 ; info.rs : son reconstitué depuis les portées du serveur ; causes « awareness » | — | P2 |
| D-019 | Space Creation | EXPERIMENTAL | `11101` | analytics | F10 ; tactics::space (sans zones) | navmesh absente | P2 |
| D-020 | Teamplay | EXPERIMENTAL | `22201` | analytics, website | F10 ; TIS (tactics::interference), non accusatoire | — | P2 |
| D-021 | Communication | ABSENT | `00000` | — | teamplay/comms planned ; ni chat vocal ni ping dans le jeu | aucun canal instrumenté | P3 |
| D-022 | Objectives | EXPERIMENTAL | `21201` | analytics | F10 ; poses, désamorçages, post-plant | — | P1 |
| D-023 | Adaptability | EXPERIMENTAL | `21201` | analytics | F10 ; KAST après défaite / victoire / série (formulas::kast_after_a_loss_a_win_and_a_losing_streak) | — | P3 |
| D-024 | Predictability | EXPERIMENTAL | `21201` | analytics | F10 ; morts et kills au même endroit (indicateur indirect, 400 u) | navmesh pour des positions nommées | P3 |
| D-025 | Consistency | TESTED | `221F1` | analytics | general/consistency 2 tested | — | P1 |
| D-026 | Win Impact | DATA_REQUIRED | `22201` | analytics, website | F10 ; WPA conservée (Shapley exact), test wpa_is_conserved_round_by_round | modèle win experimental (F8) | P2 |
| D-027 | Technical Performance | ABSENT | `10000` | analytics | technical : 4 planned ; pas de télémétrie client dans le replay | — | P2 |
| D-028 | Learning & Progression | EXPERIMENTAL | `22201` | website | F10 ; S-Growth (Theil–Sen + intervalle de Sen) côté serveur, PlayerScoresTest | — | P2 |
| D-029 | Contexte des kills (distance, pénétration, fumée, flash) | TESTED | `221F1` | analytics | kills : 10 tested | — | P1 |
| D-030 | Usage des armes | TESTED | `221F1` | analytics | weapons/usage 2 tested | — | P1 |
| D-031 | Couverture 300–500 métriques | PARTIAL | `21100` | analytics | F10 : 301 déclarées dont 270 calculées, sans doublon (catalogue généré, matrice de traçabilité) | 31 prévues bloquées (navmesh, télémétrie client, communications, données humaines) | P1 |

### E — Algorithmes propriétaires

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| E-001 | Metric Registry | TESTED | `221F1` | analytics, website | registry.rs (2 253 lignes) ; catalog.json ; App\Stats\Catalog ; 0 identifiant dupliqué | — | P1 |
| E-002 | Model Registry | EXPERIMENTAL | `22201` | analytics, website | F10 ; models.rs (data_required/experimental/validated), ps-analyze models fit | drift ; statut affiché sur la page de match | M |
| E-003 | Widget Registry | TESTED | `221F1` | website | resources/hub/widgets.json (11 types) ; App\Hub\WidgetRegistry ; HubTest | aucun type lineup ni expérience | P2 |
| E-004 | Feature Store | TESTED | `22201` | analytics | F10 ; features.rs : features.json écrit à l'ingestion, relu par models fit | drift --features (sans re-simulation), fichiers périmés détectés ; advanced::metamorphic_meta_and_feature_store | L |
| E-005 | Data Quality Engine | TESTED | `221F1` | analytics, website | quality.rs ; data_quality_rules ; affiché (MatchIntelligence) | pas de quarantaine | P2 |
| E-006 | Data Lineage | TESTED | `211F0` | analytics | lineage_finds_stale_analyses ; champ lineage de match.json | non exploité par le site | P2 |
| E-007 | Visibility Engine (analytics) | PARTIAL | `211F1` | analytics, sim | F10 ; info.rs unifie vue, mémoire, son | fumée et FOV perceptif non pris en compte | P2 |
| E-008 | Reconstruction temporelle | TESTED | `222F1` | analytics, sim | re-simulation tick à tick (collect.rs) ; final_state_hash vérifié | — | P2 |
| E-009 | Interaction Detection Engine | EXPERIMENTAL | `212F1` | analytics | F10 ; duels, engagements, changements de cible, incidents d'équipe | peek et rotation non détectés | P2 |
| E-010 | Aim Reconstruction | TESTED | `222F1` | analytics | F10 ; aim.rs, atan2, décomposition visée/recul/dispersion (ShotError) ; tests advanced.rs | — | P2 |
| E-011 | Flick Detection | EXPERIMENTAL | `21201` | analytics | F10 ; aim::flicks | seuils non calibrés | P1 |
| E-012 | Tracking (algorithme) | EXPERIMENTAL | `21201` | analytics | F10 ; aim::tracking | — | P1 |
| E-013 | Recoil Reconstruction | TESTED | `222F1` | analytics | F10 ; compensation idéale vs réelle (aim::sprays) | — | P2 |
| E-014 | Movement Analytics | TESTED | `221F1` | analytics | movement 12 tested | — | P2 |
| E-015 | Positioning Intelligence | ABSENT | `00000` | — | aucune zone ni navmesh | — | P2 |
| E-016 | Duel Detection | TESTED | `222F1` | analytics | F10 ; duel.rs ; test duel_winners_killed_the_other | — | P2 |
| E-017 | Trading Intelligence | EXPERIMENTAL | `212F1` | analytics | F10 ; faisabilité de l'échange par ligne de vue | — | P2 |
| E-018 | Space Creation (algorithme) | EXPERIMENTAL | `11101` | analytics | F10 ; tactics::space | navmesh absente | P3 |
| E-019 | Utility Intelligence | PARTIAL | `111F1` | analytics | flash : ennemis aveuglés, durée ; fumée non analysée | — | P2 |
| E-020 | Economy Intelligence | PARTIAL | `211F1` | analytics | economy/buys, efficiency | economy/decisions planned | P2 |
| E-021 | Information State Engine | EXPERIMENTAL | `21201` | analytics | F10 ; info.rs InfoIndex | — | P3 |
| E-022 | Decision Intelligence | DATA_REQUIRED | `11101` | analytics | F10 ; modèle win_limited (information de l'interface) | F8 | P3 |
| E-023 | Counterfactual Analysis | EXPERIMENTAL | `222F1` | sim, analytics, website | ps-sim-net branch.rs (divergence déterministe) ; whatif.rs ; « Et si ? » (website#13) | bots uniquement | P2 |
| E-024 | Death Cause Analysis | EXPERIMENTAL | `22201` | analytics, website | F10 ; tactics::death_causes, multi-facteurs avec preuves, « undetermined » sans preuve | confiance = force de règle, non calibrée | P2 |
| E-025 | Adaptability Engine | EXPERIMENTAL | `21201` | analytics | F10 ; adapt.* (stats.rs, extra/adv) | — | P3 |
| E-026 | Teamplay Intelligence | EXPERIMENTAL | `21201` | analytics | F10 ; TIS | — | P3 |
| E-027 | Learning Engine | PARTIAL | `11101` | website | F10 ; S-Growth | pas de transfert entraînement → match | P3 |
| E-028 | Technical Performance Engine | ABSENT | `00000` | — | pas de FPS, ping ni pertes dans le replay | — | P2 |
| E-029 | Query Planner | TESTED | `221F1` | website | App\Hub\HubQuery ; useHubData (dédoublonnage) | agrégation PHP à la requête | P2 |
| E-030 | Normalisation contextuelle | EXPERIMENTAL | `22201` | analytics | F10 ; sous-scores relatifs au lobby du match (scores.rs) | référence = population de la pool quand les données humaines existeront | P2 |
| E-031 | Intervalles d'incertitude | TESTED | `221F1` | analytics, website | inference.rs ; App\Stats\Inference ; vecteurs partagés tests/vectors/inference.json | — | P2 |
| E-032 | Calibration | DATA_REQUIRED | `22101` | analytics | F10 ; Brier, log loss, AUC, pente/ordonnée, bootstrap par match, scores par cohorte (carte) | aucune donnée humaine (F8) | P2 |
| E-033 | Reprocessing historique | TESTED | `22201` | analytics | F10 ; ps-analyze ingest reprocess --all (24/24) | non déployé | P2 |
| E-034 | Gestion du cold start | EXPERIMENTAL | `21201` | analytics, website | F10 ; S-Rating 0.2 rétréci (a priori 10 rounds), minimums d'échantillon (5 matchs constance, 8 progression), fiabilité affichée | — | P3 |
| E-035 | Détection des dérives | EXPERIMENTAL | `21101` | analytics | F10 ; models drift (PSI, Brier) | — | P3 |
| E-036 | Protection contre le farming | EXPERIMENTAL | `21101` | analytics | F10 ; S-Rating 0.2 : kill de farm = 0,5 ; identité vérifiée requise pour l'officiel | — | P2 |

### F — Scores et modèles

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| F-001 | S-Rating | EXPERIMENTAL | `222F1` | analytics, website | F10 ; rating.rs 0.2-uncalibrated : borné, sans double comptage, anti-farm, rétréci (10 rounds) | poids non ajustés (F8) | P1 |
| F-002 | S-Aim | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs (7 composantes, relatif au lobby), radar du profil | non calibré | P2 |
| F-003 | S-Movement | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs | non calibré | P2 |
| F-004 | S-Position | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs | sans navmesh | P3 |
| F-005 | S-Impact | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs (sans modèle) | — | P2 |
| F-006 | S-Decision | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs | — | P3 |
| F-007 | S-Space | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs | — | P3 |
| F-008 | S-Team | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs | — | P3 |
| F-009 | S-Awareness | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs ; absent quand tout le lobby vaut 0 (bots) | — | P3 |
| F-010 | S-Utility | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs | — | P2 |
| F-011 | S-Economy | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs | — | P3 |
| F-012 | S-Adapt | EXPERIMENTAL | `22201` | analytics, website | F10 ; scores.rs | — | P3 |
| F-013 | S-Consistency | EXPERIMENTAL | `22201` | website | F10 ; 1 − MAD/médiane du S-Rating 0.2 par match (PlayerScores) | — | P3 |
| F-014 | S-Growth | EXPERIMENTAL | `22201` | website | F10 ; pente de Theil–Sen pour 10 matchs, intervalle de Sen | — | P3 |
| F-015 | Expected Duel — xD | DATA_REQUIRED | `22201` | analytics | F10 ; modèle duel (12 variables), xD symétrisé ; exécution (DAE/duel), avantage perdu, sélection, conversions favorable/défavorable | experimental (bots) | P2 |
| F-016 | Expected Round — xR | DATA_REQUIRED | `22201` | analytics, website | F10 ; modèle win (9 variables) | experimental (bots) | P2 |
| F-017 | Expected Clutch — xC | DATA_REQUIRED | `22201` | analytics | F10 ; expected_clutches | experimental (bots) | P3 |
| F-018 | Win Probability Added — WPA | DATA_REQUIRED | `22201` | analytics, website | F10 ; WPA conservée, Shapley exact ; valeurs espace, économique (marginale), enablement, contribution au-dessus du lobby (somme nulle testée) | experimental (bots) | P2 |
| F-019 | Duel Above Expected — DAE | DATA_REQUIRED | `21201` | analytics | F10 ; Σ(issue − xD) | experimental (bots) | P3 |
| F-020 | Teammate Interference Score — TIS | EXPERIMENTAL | `22201` | analytics, website | F10 ; tactics::interference : ligne de tir, blocage, angle redondant, flash alliée, mauvais espacement, exposition prématurée (TIS v2) ; n'accuse personne ; formulas::pressure_spacing_overlap_and_counter_strafe | seuils non calibrés | P3 |
| F-021 | Decision Regret — DR | DATA_REQUIRED | `10100` | analytics | F10 ; « indéterminé » tant que le contrefactuel joueur et les données manquent | F8 | P3 |
| F-022 | Death Cause Analysis — DCA | EXPERIMENTAL | `22201` | analytics, website | F10 ; 10 facteurs avec preuves | — | P2 |

### G — Profils et analyses des matchs

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| G-001 | Profils publics | FRONTEND_READY | `221F0` | website | /{locale}/players/{steamId} (opt-in) ; PlayerSpaceTest | aucune donnée liable (F3) | P0 |
| G-002 | Profils privés (espace joueur) | FRONTEND_READY | `222F1` | website | /{locale}/app ; Steam OpenID (redirection vérifiée en production) ; mode démo (24 matchs de bots) | aucune donnée réelle (F3) | P0 |
| G-003 | Historique des matchs | FRONTEND_READY | `221F1` | website | MatchList, /app/matches/{id} | idem | P1 |
| G-004 | Comparaison des joueurs | TESTED | `222F1` | website | F10 ; /players/{a}/vs/{b} (profils publics, radar superposé), PlayerSpaceTest | — | P2 |
| G-005 | Radar de compétences | TESTED | `22201` | website | F10 ; PlayerScores::radar, composant Radar | — | P2 |
| G-006 | Progression | TESTED | `222F1` | website | F10 ; S-Growth + comparaison historique (10 derniers matchs contre les 10 précédents, intervalles disjoints) | — | P2 |
| G-007 | Records | TESTED | `22201` | website | F10 ; PlayerScores::records (échantillon minimal) | — | P3 |
| G-008 | Scoreboards personnalisables | PARTIAL | `111F1` | website | scoreboard de la page match | colonnes fixes | P3 |
| G-009 | Statistiques par round | TESTED | `221F1` | analytics, website | rounds[] de match.json | — | P1 |
| G-010 | Timeline | TESTED | `222F1` | analytics, website | F10 ; timeline.rs, test advanced::timeline_states_facts_and_swings_need_a_model ; MatchAdvanced | — | P2 |
| G-011 | Heatmaps | EXPERIMENTAL | `22201` | analytics, website | F10 ; cellules comptées par l'analyse, rendues en SVG (MatchAdvanced.tsx) | — | P2 |
| G-012 | Matrice des duels | TESTED | `22201` | analytics, website | F10 ; adv::duel_matrix ; test advanced.rs | — | P2 |
| G-013 | Probabilité de victoire | DATA_REQUIRED | `22201` | analytics, website | F10 ; courbe par round avec statut du modèle | experimental (bots) | P2 |
| G-014 | Analyses détaillées | TESTED | `221F1` | website, analytics | detail.rs ; DetailSections.tsx ; detail.test.ts | — | P1 |
| G-015 | Diagnostics (coach) | TESTED | `221F1` | analytics, website | coach.rs (6 règles) ; coach.test.ts | non calibré | P1 |
| G-016 | Highlights | TESTED | `211F1` | analytics, website | highlights.rs | pas de clip | P1 |
| G-017 | Liens vers les événements sources | PARTIAL | `111F1` | website | le replay se positionne au tick d'un événement | pas d'URL partageable par événement | P2 |
| G-018 | Page de match publique (vitrine) | FRONTEND_READY | `221F0` | website | /{locale}/matches/{id} ; e2e matches.spec.ts | aucun match en production (example=null) | P1 |

### H — Replays

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| H-001 | Enregistrement automatique | DEPLOYED | `222R1` | server, client | ps-server --replays ; serveur embarqué → <config>/replays | pas de collecte centrale (F3) | P0 |
| H-002 | Format natif versionné (.psrp) | DEPLOYED | `222R1` | protocol, sim | Project-s-protocol docs/replay-format.md : « PSRP » + version, trames FNV-1a | doc obsolète (chemins crates/game-sim) ; fichiers non signés | P3 |
| H-003 | Snapshots (état) | PARTIAL | `211R0` | sim | entrées enregistrées, état reconstruit par re-simulation | — | P3 |
| H-004 | Keyframes | TESTED | `221F0` | sim | ps-sim-net branch.rs (MAX_KEYFRAMES 512, en mémoire) | non persistées | P3 |
| H-005 | Deltas | NOT_APPLICABLE | `00000` | — | format par entrées : aucun delta d'état à stocker | — | P3 |
| H-006 | Compression | ABSENT | `00000` | protocol | aucune compression des trames | — | P3 |
| H-007 | Index temporels | ABSENT | `00000` | — | seek par re-simulation | — | P3 |
| H-008 | Replay 2D | FRONTEND_READY | `222F1` | website, analytics | ReplayViewer.tsx (665 lignes), format PSWR | aucun match en production (F3) | P1 |
| H-009 | Replay 3D texturé | ABSENT | `00000` | website | Scene3D.tsx : capsules et cônes, sans modèles ni textures | — | P2 |
| H-010 | Vue première personne | ABSENT | `00000` | — | — | — | P2 |
| H-011 | Vue troisième personne | PARTIAL | `110F0` | website | suivi d'un joueur + OrbitControls | — | P3 |
| H-012 | Caméra libre | FRONTEND_READY | `211F0` | website | OrbitControls | — | P1 |
| H-013 | Vue aérienne | FRONTEND_READY | `221F0` | website | replay 2D vue de dessus | — | P1 |
| H-014 | Suivi des joueurs | FRONTEND_READY | `211F0` | website | prop follow | — | P1 |
| H-015 | Suivi des équipements | PARTIAL | `110F0` | website | grenades affichées | arme tenue non affichée | P3 |
| H-016 | Trajectoires | PARTIAL | `110F0` | website | trajectoires de grenades | pas de traces de balles | P3 |
| H-017 | Impacts | ABSENT | `00000` | — | — | — | P3 |
| H-018 | Hitboxes (replay) | ABSENT | `00000` | — | — | — | P3 |
| H-019 | Dégâts (replay) | PARTIAL | `110F0` | website | damage.json, ShotAnalyzer | — | P3 |
| H-020 | Cônes de vision | PARTIAL | `110F0` | website | « nez » directionnel | pas de FOV réel | P3 |
| H-021 | Timeline commune 2D/3D | FRONTEND_READY | `211F0` | website | tickRef partagé | — | P1 |
| H-022 | Sélection des rounds | FRONTEND_READY | `221F0` | website | rNN.pswr par round | — | P1 |
| H-023 | Sélection des événements | PARTIAL | `110F0` | website | saut aux kills | — | P3 |
| H-024 | Annotations | ABSENT | `00000` | — | — | — | P3 |
| H-025 | Notes (replay) | ABSENT | `00000` | — | — | — | P3 |
| H-026 | Marqueurs | ABSENT | `00000` | — | — | — | P3 |
| H-027 | Favoris (replay) | ABSENT | `00000` | — | — | — | P3 |
| H-028 | Collections (replay) | ABSENT | `00000` | — | — | — | P3 |
| H-029 | Playlists | ABSENT | `00000` | — | — | — | P3 |
| H-030 | Clips | ABSENT | `00000` | — | — | — | P3 |
| H-031 | Highlights automatiques | TESTED | `211F1` | analytics | highlights.rs | non montés en clip | P1 |
| H-032 | Export vidéo | ABSENT | `00000` | — | 0 occurrence ffmpeg / MediaRecorder | — | P3 |
| H-033 | Partage (replay) | ABSENT | `00000` | — | pas de lien horodaté | — | P2 |
| H-034 | Rétention | ABSENT | `00000` | server | aucune purge | — | P3 |
| H-035 | Lecteur de replay dans le client | ABSENT | `00000` | client | Project-S status.md, limite 1 | — | P2 |

### I — Replay & Retry

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| I-001 | Reprise d'une situation réelle | PARTIAL | `210F0` | sim | branch.rs : seek au hash près | aucun chargement dans le client | P2 |
| I-002 | Restauration d'un état jouable | PARTIAL | `210F0` | sim | seeking_reproduces_the_recording | non jouable par un humain | P2 |
| I-003 | Checkpoints | TESTED | `221F0` | sim | keyframes de branch.rs | — | P2 |
| I-004 | Branching Replay Engine | TESTED | `222F1` | sim | ps-sim-net::branch ; 2 tests de divergence ; plafonds anti-replay hostile | — | P2 |
| I-005 | Ghost Replay | ABSENT | `00000` | — | — | — | P3 |
| I-006 | Reactive Bots | ABSENT | `00000` | — | — | — | P3 |
| I-007 | Behaviour Simulation | ABSENT | `00000` | — | — | — | P3 |
| I-008 | Scenario Variations | ABSENT | `00000` | — | — | — | P3 |
| I-009 | Comparaison des alternatives | EXPERIMENTAL | `221F1` | analytics, website | whatif.rs ; WhatIf.tsx (website#13) | bots uniquement | P2 |
| I-010 | Lancement depuis le site | ABSENT | `00000` | — | pas de deep link | dépend de T | P2 |
| I-011 | Lancement depuis le jeu | ABSENT | `00000` | client | — | — | P2 |
| I-012 | Transformation en exercice | ABSENT | `00000` | — | — | — | P3 |
| I-013 | Isolation des statistiques compétitives | PARTIAL | `11100` | sim, server | commandes d'entraînement refusées hors training, absentes du replay | pas de stockage officiel (F7) | P2 |

### J — Coaching

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| J-001 | Rapports post-match | TESTED | `221F1` | analytics, website | coach.rs ; docs/coach.md | 6 règles ; non calibré | P2 |
| J-002 | Forces et faiblesses | PARTIAL | `111F1` | analytics | dna.rs, coach | percentiles vides (F8) | P2 |
| J-003 | Erreurs récurrentes | ABSENT | `00000` | — | pas d'agrégation multi-matchs des conseils | — | P2 |
| J-004 | Causes des morts | ABSENT | `00000` | — | DCA planned | — | P2 |
| J-005 | Analyse des décisions | ABSENT | `00000` | — | — | — | P3 |
| J-006 | Recommandations contextualisées | PARTIAL | `111F1` | analytics | drills.rs (table conseil → exercice) | — | P2 |
| J-007 | Replays associés | PARTIAL | `110F1` | website | conseils de la page match | pas de lien vers l'instant | P2 |
| J-008 | Rapports périodiques | ABSENT | `00000` | — | — | — | P3 |
| J-009 | Objectifs | PARTIAL | `111F1` | website | widget goal | — | P2 |
| J-010 | Programmes d'entraînement | ABSENT | `00000` | — | — | — | P3 |
| J-011 | Détection des régressions | ABSENT | `00000` | — | — | — | P3 |
| J-012 | Assistant analytique personnel | ABSENT | `00000` | — | — | — | P3 |
| J-013 | Interrogation des statistiques en langage naturel | ABSENT | `00000` | — | — | — | P3 |
| J-014 | Génération de dashboards personnalisés | PARTIAL | `111F1` | website | 16 profils prédéfinis | pas de génération depuis les données du joueur | P2 |

### K — Academy

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| K-001 | Aim Trainer web | ABSENT | `00000` | — | aucune route ; /en/academy → 404 | — | P2 |
| K-002 | Aim Trainer natif | PARTIAL | `111R0` | content, sim | carte aim_redline_ps, mode training, cibles (dummy) | ni exercice chronométré ni score | P2 |
| K-003 | Flick Trainer | ABSENT | `00000` | — | — | — | P3 |
| K-004 | Tracking Trainer | ABSENT | `00000` | — | — | — | P3 |
| K-005 | Recoil Simulator | PARTIAL | `111P1` | website | RecoilPattern (/arsenal) | pas interactif | P2 |
| K-006 | Movement Trainer | ABSENT | `00000` | — | — | — | P3 |
| K-007 | Counter-strafe Trainer | ABSENT | `00000` | — | — | — | P3 |
| K-008 | Crosshair Generator | ABSENT | `00000` | — | cvars cl_crosshair* ; aucun générateur ni code de partage | — | P2 |
| K-009 | Map Explorer 2D | PARTIAL | `111P1` | website | MapPlan (/maps/{id}) | — | P2 |
| K-010 | Map Explorer 3D | ABSENT | `00000` | — | — | — | P3 |
| K-011 | Scenario Generator | ABSENT | `00000` | — | — | — | P3 |
| K-012 | Entraînements générés depuis les erreurs | PARTIAL | `111F0` | analytics | drills.rs (exercices nommés) | aucun exercice jouable | P2 |
| K-013 | Difficulté adaptative | ABSENT | `00000` | — | — | — | P3 |
| K-014 | Répétition espacée | ABSENT | `00000` | — | — | — | P3 |
| K-015 | Classements (Academy) | ABSENT | `00000` | — | — | — | P3 |
| K-016 | Records (Academy) | ABSENT | `00000` | — | — | — | P3 |
| K-017 | Mesure du transfert vers les matchs réels | DATA_REQUIRED | `00000` | — | F8 | — | P3 |

### L — Project S Lab

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| L-001 | Comparaison des sensibilités | ABSENT | `00000` | — | — | — | P3 |
| L-002 | Comparaison des crosshairs | ABSENT | `00000` | — | — | — | P3 |
| L-003 | Comparaison des résolutions | ABSENT | `00000` | — | — | — | P3 |
| L-004 | Comparaison des configurations | ABSENT | `00000` | — | — | — | P3 |
| L-005 | Comparaison des routines | ABSENT | `00000` | — | — | — | P3 |
| L-006 | Expériences A/B | DATA_REQUIRED | `21100` | analytics | experiment.rs (Welch, ABBA, bootstrap, bêta-binomial) ; tests sur formes closes | ni interface ni données humaines appariées | P3 |
| L-007 | Tests croisés (ABBA) | DATA_REQUIRED | `21100` | analytics | abba_cancels_a_linear_drift | idem | P3 |
| L-008 | Randomisation | DATA_REQUIRED | `21100` | analytics | resampling_is_seeded_and_exact_on_degenerate_cases | idem | P3 |
| L-009 | Historique des expériences | ABSENT | `00000` | — | — | — | P3 |
| L-010 | Mesure de progression (Lab) | ABSENT | `00000` | — | — | — | P3 |
| L-011 | Incertitude (Lab) | DATA_REQUIRED | `21100` | analytics | intervalles bootstrap et bayésiens | idem | P3 |
| L-012 | Comparaison avant/après | PARTIAL | `110F0` | website | widget compare | non relié à une expérience | P3 |

### M — Player DNA, Role Intelligence et Skill Tree

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| M-001 | Signature comportementale | DATA_REQUIRED | `211F0` | analytics | dna.rs ; dna_axes_and_percentiles | percentiles vides (F8) ; non affichée | P3 |
| M-002 | Styles de jeu | DATA_REQUIRED | `111F0` | analytics | dna_similarity_and_traits | idem | P3 |
| M-003 | Profils mixtes | ABSENT | `00000` | — | — | — | P3 |
| M-004 | Clustering | ABSENT | `00000` | — | — | — | P3 |
| M-005 | Compatibilité entre joueurs | PARTIAL | `111F0` | analytics | similarité DNA | — | P3 |
| M-006 | Synergie | ABSENT | `00000` | — | — | — | P3 |
| M-007 | Détection dynamique des rôles | EXPERIMENTAL | `211F1` | analytics, website | role.rs ; roles_are_shares_of_the_team ; affiché (MatchIntelligence) | seuils non calibrés | P3 |
| M-008 | Détection par action, round et match | PARTIAL | `111F0` | analytics | rôle par match uniquement | — | P3 |
| M-009 | Comparaison contextualisée par rôle | ABSENT | `00000` | — | — | — | P3 |
| M-010 | Arbre de compétences (moteur) | TESTED | `211F0` | analytics | skills.rs ; skill_tree_statuses | contenu et seuils non écrits ; non affiché | P3 |
| M-011 | Compétences mécaniques | ABSENT | `00000` | — | — | contenu non écrit | P3 |
| M-012 | Compétences tactiques | ABSENT | `00000` | — | — | — | P3 |
| M-013 | Compétences collectives | ABSENT | `00000` | — | — | — | P3 |
| M-014 | Progression réelle | DATA_REQUIRED | `00000` | — | F8 | — | P3 |
| M-015 | Exercices associés | PARTIAL | `111F0` | analytics | drills.rs | — | P3 |
| M-016 | Replays associés (skill tree) | ABSENT | `00000` | — | — | — | P3 |
| M-017 | Niveaux de maîtrise | PARTIAL | `110F0` | analytics | statuts du moteur | — | P3 |
| M-018 | Niveaux de confiance | PARTIAL | `111F0` | analytics | intervalles d'inference.rs | — | P3 |

### N — Personal Hub

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| N-001 | Pages multiples | TESTED | `222F1` | website | lib/hub.ts addPage ; limite 30 pages ; hub.test.ts | aucune donnée réelle (F3) | P1 |
| N-002 | Création de pages | TESTED | `222F1` | website | addPage | — | P1 |
| N-003 | Suppression de pages | TESTED | `222F1` | website | removePage | — | P1 |
| N-004 | Duplication de pages | TESTED | `222F1` | website | duplicatePage | — | P1 |
| N-005 | Réorganisation des pages | TESTED | `222F1` | website | movePage | pas de glisser-déposer des onglets | P1 |
| N-006 | Drag and drop des widgets | TESTED | `222F1` | website | Grid.tsx onPointerDown ; moveWidget, settle | — | P1 |
| N-007 | Redimensionnement | TESTED | `222F1` | website | resizeWidget, clampSize | — | P1 |
| N-008 | Sections | ABSENT | `00000` | website | une grille par page | — | P2 |
| N-009 | Colonnes | PARTIAL | `211F1` | website | grille 12 colonnes | pas de colonnes nommées | P3 |
| N-010 | Onglets | PARTIAL | `211F1` | website | une page = un onglet | pas d'onglets dans une page | P3 |
| N-011 | Groupes | ABSENT | `00000` | website | filtres de groupe (UA §53) absents | — | P2 |
| N-012 | Grille responsive | TESTED | `221F1` | website | readingOrder() en mobile | — | P1 |
| N-013 | Mode édition | TESTED | `221F1` | website | Editor.tsx | — | P1 |
| N-014 | Mode consultation | TESTED | `221F1` | website | Hub.tsx | — | P1 |
| N-015 | Historique (annuler / rétablir) | TESTED | `221F1` | website | record, undo, redo ; LIMIT_HISTORY 100 | — | P1 |
| N-016 | Restauration (révisions) | TESTED | `222F1` | website | table workspace_revisions ; route hub.restore ; HubTest | — | P1 |
| N-017 | Sauvegarde automatique | TESTED | `222F1` | website | PUT /app/hub/workspace | — | P1 |
| N-018 | Widgets génériques | TESTED | `221F1` | website | 11 types | — | P1 |
| N-019 | Bibliothèque de widgets | TESTED | `221F1` | website | Editor.tsx | — | P1 |
| N-020 | Recherche de widgets | TESTED | `211F1` | website | Editor.tsx | — | P1 |
| N-021 | Configuration des métriques | TESTED | `221F1` | website | compatible(metric, type) | — | P1 |
| N-022 | Configuration des graphiques | PARTIAL | `211F1` | website | accents, tailles | ni axe ni échelle | P3 |
| N-023 | Filtres globaux | TESTED | `221F1` | website | filtres de page (période, carte, mode, résultat, N derniers) | — | P1 |
| N-024 | Filtres locaux | TESTED | `221F1` | website | effectiveFilters | — | P1 |
| N-025 | Comparaisons | TESTED | `221F1` | website | widget compare | — | P1 |
| N-026 | Objectifs | TESTED | `221F1` | website | widget goal, goalProgress | — | P1 |
| N-027 | Notes | TESTED | `221F1` | website | widget note | — | P1 |
| N-028 | Favoris | ABSENT | `00000` | — | — | — | P3 |
| N-029 | Métriques personnalisées | ABSENT | `00000` | — | langage de métriques non écrit (UA §55) | — | P2 |
| N-030 | Explorateur statistique | PARTIAL | `111F1` | website | widgets by_field, histogram | pas d'explorateur libre (UA §54) | P2 |
| N-031 | Requêtes sauvegardées | PARTIAL | `110F1` | website | une requête = un widget sauvegardé | — | P3 |
| N-032 | Drill-down | ABSENT | `00000` | — | 0 occurrence | — | P2 |
| N-033 | Import | TESTED | `211F1` | website | importPages() | — | P1 |
| N-034 | Export | TESTED | `211F1` | website | toTemplate() (configuration sans notes) | — | P1 |
| N-035 | Partage | ABSENT | `00000` | — | pas de lien de partage | — | P3 |
| N-036 | Galerie communautaire | ABSENT | `00000` | — | 16 profils fixes ; pas de marketplace (UA §60) | — | P3 |
| N-037 | Confidentialité | TESTED | `222F1` | website | hub privé (auth) ; profil public opt-in ; démo jamais lue par les profils | — | P1 |
| N-038 | Profil Essential | TESTED | `221F1` | website | presets.json essential | — | P1 |
| N-039 | Profil Competitive | TESTED | `221F1` | website | presets.json competitive | — | P1 |
| N-040 | Profil Aim Specialist | TESTED | `221F1` | website | presets.json aim | — | P1 |
| N-041 | Profil Tactical Player | TESTED | `221F1` | website | presets.json tactical | — | P1 |
| N-042 | Profil Entry Player | TESTED | `221F1` | website | presets.json entry | — | P1 |
| N-043 | Profil Support Player | TESTED | `221F1` | website | presets.json support | — | P1 |
| N-044 | Profil Sniper | TESTED | `221F1` | website | presets.json sniper | — | P1 |
| N-045 | Profil IGL | TESTED | `221F1` | website | presets.json igl | — | P1 |
| N-046 | Profil Coach | TESTED | `221F1` | website | presets.json coach | — | P1 |
| N-047 | Profil Analyst | TESTED | `221F1` | website | presets.json analyst | — | P1 |
| N-048 | Profil Improvement | TESTED | `221F1` | website | presets.json improvement | — | P1 |
| N-049 | Profil Technical | TESTED | `221F1` | website | presets.json technical | widgets techniques sans métrique calculée (technical 0/4) | P1 |
| N-050 | Profil Content Creator | TESTED | `221F1` | website | presets.json creator | — | P1 |
| N-051 | Profil Minimalist | TESTED | `221F1` | website | presets.json minimalist | — | P1 |
| N-052 | Profil Ultimate | TESTED | `221F1` | website | presets.json ultimate | — | P1 |
| N-053 | Profil Blank Canvas | TESTED | `221F1` | website | presets.json blank | — | P1 |
| N-054 | Profil Utility Specialist | TESTED | `22201` | website | F10 ; presets.json utility ; HubTest (17 profils) | — | P2 |

### O — Meta Analytics

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| O-001 | Statistiques globales | EXPERIMENTAL | `22201` | analytics, website | F10 ; meta.json, /meta (pools officiel, hors classement, test jamais mélangés) | aucune donnée réelle (F3) | P2 |
| O-002 | Statistiques des armes | EXPERIMENTAL | `22201` | analytics, website | F10 ; part des kills, HS, précision, dégâts par tir, avec intervalles groupés | — | P2 |
| O-003 | Statistiques des maps | EXPERIMENTAL | `22201` | analytics, website | F10 ; victoires attaque, poses, post-plant par carte | — | P2 |
| O-004 | Statistiques des équipements | EXPERIMENTAL | `22201` | analytics, website | F10 ; confrontations d'achats, courbe d'écart d'équipement | — | P3 |
| O-005 | Statistiques des positions | PARTIAL | `21101` | analytics, website | F10 ; heatmap communautaire des morts affichée sur /meta | pas de zones | P3 |
| O-006 | Statistiques des stratégies | ABSENT | `00000` | — | — | — | P3 |
| O-007 | Statistiques par rang | BLOCKED | `00000` | — | pas de rangs (domaine B) | — | P3 |
| O-008 | Statistiques par rôle | EXPERIMENTAL | `22201` | analytics, website | F10 ; meta.roles | — | P3 |
| O-009 | Statistiques par côté | EXPERIMENTAL | `22201` | analytics, website | F10 ; victoires de l'attaque par carte et global | — | P3 |
| O-010 | Tendances | EXPERIMENTAL | `21201` | analytics, website | F10 ; volumes par mois ; record-bots date désormais ses replays | — | P3 |
| O-011 | Comparaisons entre patchs | EXPERIMENTAL | `22201` | analytics, website | F10 ; meta.by_version (victoires de l'attaque, part des kills par arme) | — | P3 |
| O-012 | Comparaisons entre saisons | BLOCKED | `00000` | — | pas de saisons (domaine B) | — | P3 |
| O-013 | Classements (meta) | TESTED | `22201` | analytics, website | F10 ; meta.leaderboard (pool officielle, comptes vérifiés, ≥ 200 rounds) ; nom seulement pour un profil public (MatchesTest) | aucun compte vérifié pour l'instant | P3 |
| O-014 | Heatmaps communautaires | EXPERIMENTAL | `22201` | analytics, website | F10 ; death_cells affichées sur /meta | — | P3 |
| O-015 | Explorateur statistique avancé | EXPERIMENTAL | `22201` | analytics, website | F10 ; meta.metrics (chaque métrique ratio/médiane, globale et par carte) | — | P3 |
| O-016 | Dashboard d'équilibrage pour les développeurs | EXPERIMENTAL | `22201` | analytics, website | F10 ; meta.balance (intervalle qui exclut 50 %), kills par achat | — | P2 |

### P — Smart Lineup Engine

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| P-001 | Simulateur manuel | DEPLOYED | `222P1` | sim, website | calculateur /lineups (ps-lineup-wasm, worker ; .wasm servi en production, 978 343 octets) ; e2e lineups.spec.ts | .wasm de 444ec40 avec le contenu 0.5.0 (F6) | P1 |
| P-002 | Sélection des positions XYZ | DEPLOYED | `221P1` | website | LineupCalculator.tsx | — | P3 |
| P-003 | Sélection depuis une map 2D | DEPLOYED | `221P1` | website | MapPlan (clic → coordonnées) | — | P3 |
| P-004 | Sélection depuis une map 3D | ABSENT | `00000` | — | — | — | P3 |
| P-005 | Sélection de la cible | DEPLOYED | `222P1` | sim, website | target.rs | — | P3 |
| P-006 | Sélection des équipements | DEPLOYED | `221P1` | website | fumigène, flash, molotov | — | P3 |
| P-007 | Configuration de la posture | DEPLOYED | `222P1` | sim | crouched_throw testé | — | P3 |
| P-008 | Configuration de l'orientation | DEPLOYED | `222P1` | sim | angles du lancer | — | P3 |
| P-009 | Configuration du mouvement | ABSENT | `00000` | sim | lancers en course et sautés non pris en charge (throw.rs) | — | P2 |
| P-010 | Configuration du timing | PARTIAL | `111P0` | sim | lancer plein, lob, mi-force | pas de relâchement libre | P3 |
| P-011 | Calcul des trajectoires | DEPLOYED | `222P1` | sim | moteur natif partagé | — | P3 |
| P-012 | Collisions (lineups) | DEPLOYED | `222P1` | sim | lob_over_the_wall_lands_behind_it | arêtes et tunneling non testés spécifiquement | P3 |
| P-013 | Rebonds | DEPLOYED | `222P1` | sim | moteur natif | — | P3 |
| P-014 | Friction | DEPLOYED | `222P1` | sim | moteur natif | — | P3 |
| P-015 | Restitution | DEPLOYED | `222P1` | sim | moteur natif | — | P3 |
| P-016 | Activation | DEPLOYED | `222P1` | sim | moteur natif | — | P3 |
| P-017 | Zone d'effet | DEPLOYED | `211P1` | sim | fumée voxel, flash, molotov | — | P3 |
| P-018 | Parité physique avec le moteur natif | TESTED | `222P1` | sim | tests/fidelity.rs ; .wasm identique au natif sous Node (37 981 simulations) | lancers à l'arrêt seulement ; .wasm de production ≠ simulation v0.5.0 (F6) | P1 |
| P-019 | Recherche automatique | DEPLOYED | `222P1` | sim | search.rs (10 tests) | heuristique, sans optimum garanti | P3 |
| P-020 | Recherche depuis une position fixe | DEPLOYED | `222P1` | sim | fixed_position_search | — | P3 |
| P-021 | Recherche depuis une zone | DEPLOYED | `222P1` | sim | anchored_only_zone_search_uses_landmarks | ps_citadel : 0 solution ancrée (audit du 04/12) | P3 |
| P-022 | Recherche inverse | ABSENT | `00000` | — | — | — | P3 |
| P-023 | Recherche depuis un replay | ABSENT | `00000` | — | — | — | P3 |
| P-024 | Recherche multicritère | PARTIAL | `211P1` | sim | score.rs | pondérations non justifiées par des données | P3 |
| P-025 | Recherche avec repères obligatoires | DEPLOYED | `221P1` | sim | anchored_only | — | P3 |
| P-026 | Raffinement | TESTED | `221P1` | sim | search.rs | — | P2 |
| P-027 | Optimisation | TESTED | `221P1` | sim | lineup_bench : 150 512 simulations en 0,26 s (20 threads, 04/12) | — | P2 |
| P-028 | Validation native | TESTED | `222R1` | sim | fidelity.rs | — | P2 |
| P-029 | Comparaison des solutions | PARTIAL | `111P1` | website | liste triée | — | P3 |
| P-030 | Progression de recherche | TESTED | `221P1` | sim, website | progression du worker | — | P2 |
| P-031 | Annulation | TESTED | `221P1` | sim, website | annulation | — | P2 |
| P-032 | Cache | ABSENT | `00000` | — | — | — | P3 |
| P-033 | Budgets de calcul | TESTED | `222P1` | sim | budget_is_respected_single_thread | — | P2 |

### Q — Smart Landmark Engine

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| Q-001 | Position Anchor Engine | TESTED | `221P1` | sim | ps-lineup anchors.rs ; finds_the_concave_corner_and_wall_ends | reproductibilité humaine non mesurée | P3 |
| Q-002 | Crosshair Anchor Engine | PARTIAL | `211P1` | sim | crosshair_anchors_are_visible_convex_corners | FOV, résolution et qualité ignorés | P3 |
| Q-003 | Détection des coins de murs | TESTED | `221P1` | sim | idem | — | P3 |
| Q-004 | Intersections | PARTIAL | `111P0` | sim | coins concaves et convexes | — | P3 |
| Q-005 | Bordures | PARTIAL | `111P0` | sim | bouts de murs | — | P3 |
| Q-006 | Renfoncements | PARTIAL | `111P0` | sim | coins concaves | — | P3 |
| Q-007 | Piliers | ABSENT | `00000` | — | — | — | P3 |
| Q-008 | Caisses | ABSENT | `00000` | — | props inconnus de la simulation | — | P3 |
| Q-009 | Changements de textures | ABSENT | `00000` | — | textures inconnues de la simulation | — | P3 |
| Q-010 | Transitions de matériaux | ABSENT | `00000` | — | — | — | P3 |
| Q-011 | Décals statiques | ABSENT | `00000` | — | — | — | P3 |
| Q-012 | Repères architecturaux | PARTIAL | `111P0` | sim | géométrie des brushes | — | P3 |
| Q-013 | Positions de blocage naturelles | PARTIAL | `111P0` | sim | coins | — | P3 |
| Q-014 | Validation de l'accessibilité | TESTED | `221P1` | sim | teleport_is_refused_where_the_player_does_not_fit | — | P3 |
| Q-015 | Détection de repères visibles | PARTIAL | `211P1` | sim | visibilité géométrique | — | P3 |
| Q-016 | Analyse du contraste | ABSENT | `00000` | — | nécessite le rendu | — | P3 |
| Q-017 | Analyse de l'unicité | ABSENT | `00000` | — | — | — | P3 |
| Q-018 | Analyse de la stabilité | ABSENT | `00000` | — | — | — | P3 |
| Q-019 | Compatibilité multi-FOV | ABSENT | `00000` | — | — | — | P3 |
| Q-020 | Compatibilité multi-résolution | ABSENT | `00000` | — | — | — | P3 |
| Q-021 | Compatibilité multi-qualité graphique | ABSENT | `00000` | — | — | — | P3 |
| Q-022 | Recherche conjointe position/visée | PARTIAL | `211P1` | sim | anchored_only_zone_search_uses_landmarks | ps_citadel : 0 solution ancrée | P3 |
| Q-023 | Instructions automatiques | PARTIAL | `111P1` | sim, website | export setpos/setang | pas d'instructions rédigées | P3 |
| Q-024 | Classement selon la facilité de reproduction | PARTIAL | `111P1` | sim | score.rs (simplicité) | non calibré | P3 |

### R — Robustness Engine

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| R-001 | Simulation Monte Carlo | TESTED | `222P1` | sim | robust.rs ; robustness_counts_ledge_falls_as_failures_and_walls_as_invalid (sim#15) | — | P3 |
| R-002 | Variations de position | TESTED | `221P1` | sim | ErrorModel | hypothèses non mesurées | P3 |
| R-003 | Variations de visée | TESTED | `221P1` | sim | ErrorModel | idem | P3 |
| R-004 | Variations de timing | PARTIAL | `111P0` | sim | — | — | P3 |
| R-005 | Variations de mouvement | ABSENT | `00000` | — | lancers en mouvement non pris en charge | — | P3 |
| R-006 | Analyse de sensibilité | CODE_ONLY | `20000` | sim | robust::tolerance_map | aucun test (audit du 04/12, anomalie 9) | P2 |
| R-007 | Taux de réussite | TESTED | `222P1` | sim | Wilson (wilson_matches_reference_values) | — | P3 |
| R-008 | Incertitude | TESTED | `222P1` | sim | intervalles de Wilson | — | P3 |
| R-009 | Tolérance aux erreurs | DATA_REQUIRED | `211P0` | sim | ErrorModel documenté | aucune mesure humaine (F8) | P3 |
| R-010 | Difficulté | ABSENT | `00000` | — | 0 occurrence dans ps-lineup et le site | — | P3 |
| R-011 | Mémorisation | ABSENT | `00000` | — | — | — | P3 |
| R-012 | Lineup Quality Score | PARTIAL | `211P1` | sim | score.rs | non calibré | P3 |
| R-013 | Classement multicritère | PARTIAL | `211P1` | sim | score.rs | — | P3 |
| R-014 | Validation humaine | DATA_REQUIRED | `00000` | — | F8 | — | P3 |
| R-015 | Calibration (robustesse) | DATA_REQUIRED | `00000` | — | F8 | — | P3 |

### S — Vidéos automatiques des stuffs

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| S-001 | Véritable map texturée | ABSENT | `00000` | — | 0 occurrence ffmpeg / MediaRecorder / mp4 ; viewer 3D schématique | le client sait capturer (capture.rs, autotest) : base possible | P3 |
| S-002 | Véritables matériaux | ABSENT | `00000` | — | — | — | P3 |
| S-003 | Véritables équipements | ABSENT | `00000` | — | — | — | P3 |
| S-004 | Vue première personne (vidéo) | ABSENT | `00000` | — | — | — | P3 |
| S-005 | Position exacte du joueur | ABSENT | `00000` | — | — | — | P3 |
| S-006 | Orientation exacte | ABSENT | `00000` | — | — | — | P3 |
| S-007 | Crosshair (vidéo) | ABSENT | `00000` | — | — | — | P3 |
| S-008 | Repère de placement | ABSENT | `00000` | — | — | — | P3 |
| S-009 | Repère de visée | ABSENT | `00000` | — | — | — | P3 |
| S-010 | Instructions (vidéo) | ABSENT | `00000` | — | — | — | P3 |
| S-011 | Lancer | ABSENT | `00000` | — | — | — | P3 |
| S-012 | Trajectoire (vidéo) | ABSENT | `00000` | — | — | — | P3 |
| S-013 | Collisions (vidéo) | ABSENT | `00000` | — | — | — | P3 |
| S-014 | Rebonds (vidéo) | ABSENT | `00000` | — | — | — | P3 |
| S-015 | Résultat final | ABSENT | `00000` | — | — | — | P3 |
| S-016 | Aperçu interactif | PARTIAL | `110P0` | website | trajectoire sur le plan 2D du calculateur | — | P3 |
| S-017 | Vidéo explicative | ABSENT | `00000` | — | — | — | P3 |
| S-018 | Vidéo courte | ABSENT | `00000` | — | — | — | P3 |
| S-019 | Captures | PARTIAL | `211P1` | client, website | capture.rs + autotest ; captures CI par release | scènes, pas lineups ; bloquées (F4) | P3 |
| S-020 | Miniatures | PARTIAL | `111P1` | content | miniatures de cartes | pas de lineups | P3 |
| S-021 | Encodage | ABSENT | `00000` | — | — | — | P3 |
| S-022 | Stockage (vidéos) | ABSENT | `00000` | — | — | — | P3 |
| S-023 | Lecture depuis le site | ABSENT | `00000` | — | CSP media-src 'self' prête, aucun média | — | P3 |
| S-024 | Validation de la fidélité physique (vidéo) | ABSENT | `00000` | — | — | — | P3 |

### T — Console et intégration native

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| T-001 | setpos | DEPLOYED | `222R1` | sim, server, client | ps-sim training.rs ; server training.rs (server#13) ; console du client (client#38) ; client alpha.10, serveur v0.3.0 | inutilisable sur le serveur officiel (F1) ; mode training uniquement | P3 |
| T-002 | getpos | DEPLOYED | `222R1` | sim, server, client | TrainingCmd::GetPos | idem | P3 |
| T-003 | getpos_exact | ABSENT | `00000` | — | 0 occurrence | getpos imprime déjà un bloc de commandes | P3 |
| T-004 | setang | DEPLOYED | `222R1` | sim, server, client | TrainingCmd::SetAng | idem | P3 |
| T-005 | getang | ABSENT | `00000` | — | 0 occurrence | inclus dans getpos | P3 |
| T-006 | lookat | CODE_ONLY | `10100` | sim | ps-lineup anchors.rs (angles vers un point) | pas de commande console | P3 |
| T-007 | getlookat | ABSENT | `00000` | — | — | — | P3 |
| T-008 | getstate | ABSENT | `00000` | — | — | — | P3 |
| T-009 | setstance | DEPLOYED | `222R1` | sim, server, client | TrainingCmd::SetStance | idem | P3 |
| T-010 | setvelocity | ABSENT | `00000` | — | — | — | P3 |
| T-011 | give | ABSENT | `00000` | — | — | — | P2 |
| T-012 | reset_round | ABSENT | `00000` | — | méthode interne des bots seulement (bots/team.rs) | — | P2 |
| T-013 | reset_position | ABSENT | `00000` | — | — | — | P3 |
| T-014 | lineup_load | ABSENT | `00000` | — | — | — | P2 |
| T-015 | lineup_preview | ABSENT | `00000` | — | — | — | P3 |
| T-016 | lineup_test | ABSENT | `00000` | — | — | — | P3 |
| T-017 | lineup_reset | ABSENT | `00000` | — | — | — | P3 |
| T-018 | lineup_capture | ABSENT | `00000` | — | — | — | P3 |
| T-019 | Copie des commandes (site) | DEPLOYED | `221P1` | website | export setpos/setang du calculateur | — | P3 |
| T-020 | Import des coordonnées | PARTIAL | `111R1` | client | collage d'un bloc getpos dans la console | — | P2 |
| T-021 | Chargement d'un stuff par identifiant | ABSENT | `00000` | — | ids par contenu (export.rs) sans commande | — | P2 |
| T-022 | Deep links | ABSENT | `00000` | — | aucun schéma d'URL enregistré | — | P2 |
| T-023 | Lancement des sessions d'entraînement | PARTIAL | `111R1` | client | partie locale en mode Entraînement (ui.rs) | pas depuis le site | P2 |
| T-024 | Restauration des positions et orientations | DEPLOYED | `222R1` | sim | lineup reproduit au bit près (tests) | — | P3 |
| T-025 | Compatibilité des versions | PARTIAL | `121R1` | server, docs | GAME_PROTOCOL + empreinte des données | protocole 2 publié, serveur officiel en 1 (F1) ; COMPATIBILITY_MATRIX.md arrêtée à 2026.11-alpha.1 | P0 |
| T-026 | Restrictions côté serveur | TESTED | `222R1` | server | refus hors training, slot de la connexion, débit borné (docs/training-commands.md) | — | P2 |
| T-027 | Blocage des commandes privilégiées en compétition | TESTED | `222R1` | server, sim | refus hors training ; aucun client hôte sur un dédié (listen_host=false) | — | P2 |

### U — Lineup Knowledge Base et Lineup Mastery

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| U-001 | Bibliothèque personnelle | ABSENT | `00000` | — | aucun stockage par compte | — | P2 |
| U-002 | Bibliothèque d'équipe | BLOCKED | `00000` | — | pas d'équipes (domaine V) | — | P3 |
| U-003 | Bibliothèque communautaire | ABSENT | `00000` | — | — | — | P3 |
| U-004 | Brouillons | ABSENT | `00000` | — | — | — | P3 |
| U-005 | Favoris (lineups) | ABSENT | `00000` | — | — | — | P3 |
| U-006 | Collections (lineups) | ABSENT | `00000` | — | — | — | P3 |
| U-007 | Publication volontaire | ABSENT | `00000` | — | — | — | P3 |
| U-008 | Partage (lineups) | PARTIAL | `110P0` | website | URL /lineups/{map} | pas de lien vers un lineup précis | P3 |
| U-009 | Tags | ABSENT | `00000` | — | — | — | P3 |
| U-010 | Recherche (lineups) | ABSENT | `00000` | — | — | — | P3 |
| U-011 | Filtres (lineups) | ABSENT | `00000` | — | — | — | P3 |
| U-012 | Vidéos (lineups) | ABSENT | `00000` | — | voir domaine S | — | P3 |
| U-013 | Commandes (lineups) | DEPLOYED | `221P1` | website | voir domaine T | — | P3 |
| U-014 | Détection des doublons | CODE_ONLY | `21100` | sim | id par contenu (export.rs) | — | P3 |
| U-015 | Variantes | ABSENT | `00000` | — | — | — | P3 |
| U-016 | Validation communautaire | ABSENT | `00000` | — | — | — | P3 |
| U-017 | Signalement | ABSENT | `00000` | — | — | — | P3 |
| U-018 | Versionnement (lineups) | CODE_ONLY | `21100` | sim | hash de contenu (export.rs) | — | P3 |
| U-019 | Revalidation après patch | CODE_ONLY | `21100` | sim | export::revalidate | aucun job | P3 |
| U-020 | Régénération des vidéos | ABSENT | `00000` | — | — | — | P3 |
| U-021 | Proposition de remplacement | ABSENT | `00000` | — | — | — | P3 |
| U-022 | Prégénération de stuffs pour les nouvelles maps | ABSENT | `00000` | — | — | — | P3 |
| U-023 | Exercices d'apprentissage | ABSENT | `00000` | — | — | — | P3 |
| U-024 | Suivi des tentatives | ABSENT | `00000` | — | — | — | P3 |
| U-025 | Taux de réussite (joueur) | ABSENT | `00000` | — | — | — | P3 |
| U-026 | Erreurs de placement | ABSENT | `00000` | — | — | — | P3 |
| U-027 | Erreurs de visée | ABSENT | `00000` | — | — | — | P3 |
| U-028 | Progression (lineups) | ABSENT | `00000` | — | — | — | P3 |
| U-029 | Maîtrise (lineups) | ABSENT | `00000` | — | — | — | P3 |
| U-030 | Intégration au Skill Tree | ABSENT | `00000` | — | — | — | P3 |

### V — Teams, Scouting et Esport

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| V-001 | Création d'équipes | ABSENT | `00000` | — | 0 occurrence ; /en/teams → 404 | — | P3 |
| V-002 | Gestion des membres | ABSENT | `00000` | — | — | — | P3 |
| V-003 | Rôles (équipe) | ABSENT | `00000` | — | — | — | P3 |
| V-004 | Permissions (équipe) | ABSENT | `00000` | — | — | — | P3 |
| V-005 | Roster | ABSENT | `00000` | — | — | — | P3 |
| V-006 | Statistiques collectives | ABSENT | `00000` | — | — | — | P3 |
| V-007 | Comparaisons (équipes) | ABSENT | `00000` | — | — | — | P3 |
| V-008 | Synergie (équipe) | ABSENT | `00000` | — | — | — | P3 |
| V-009 | Scouting | ABSENT | `00000` | — | — | — | P3 |
| V-010 | Recrutement | ABSENT | `00000` | — | — | — | P3 |
| V-011 | Scrim Tracker | ABSENT | `00000` | — | — | — | P3 |
| V-012 | Playbooks | ABSENT | `00000` | — | — | — | P3 |
| V-013 | Map Planner | ABSENT | `00000` | — | — | — | P3 |
| V-014 | Bibliothèque d'utilitaires | ABSENT | `00000` | — | — | — | P3 |
| V-015 | Stuffs d'équipe | ABSENT | `00000` | — | — | — | P3 |
| V-016 | Annotations collectives | ABSENT | `00000` | — | — | — | P3 |
| V-017 | Analyse collective des replays | ABSENT | `00000` | — | — | — | P3 |
| V-018 | Coach Dashboard | PARTIAL | `111F1` | website | profil « Coach » du hub (personnel) | pas multi-joueurs | P3 |
| V-019 | Tournament Hub | ABSENT | `00000` | — | — | — | P3 |
| V-020 | Tournois | ABSENT | `00000` | — | — | — | P3 |
| V-021 | Brackets | ABSENT | `00000` | — | — | — | P3 |
| V-022 | Calendrier | ABSENT | `00000` | — | — | — | P3 |
| V-023 | Classements (esport) | ABSENT | `00000` | — | — | — | P3 |
| V-024 | Esport Database | ABSENT | `00000` | — | — | — | P3 |
| V-025 | Profils compétitifs | ABSENT | `00000` | — | — | — | P3 |
| V-026 | Challenges communautaires | ABSENT | `00000` | — | — | — | P3 |
| V-027 | Outils de création de contenu | ABSENT | `00000` | — | profil « Content Creator » du hub seulement | — | P3 |

### W — Game Intel et recherche globale

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| W-001 | Encyclopédie des armes | DEPLOYED | `222P1` | website, content | /arsenal depuis game-data.json | contenu 0.5.0 (F4) | P3 |
| W-002 | Encyclopédie des équipements | PARTIAL | `111P1` | website | grenades sur /arsenal | armure et kit non décrits | P3 |
| W-003 | Encyclopédie des maps | DEPLOYED | `212P1` | website | /maps/{id} | de_kovna absente (F4) | P3 |
| W-004 | Caractéristiques officielles | DEPLOYED | `222P1` | website | valeurs lues du contenu (GameContent.php) ; GameTextsTest | — | P3 |
| W-005 | Patterns de recoil | DEPLOYED | `222P1` | website | RecoilPattern | — | P3 |
| W-006 | Callouts | PARTIAL | `111P1` | website | libellés de carte sur MapPlan | pas de liste de callouts | P3 |
| W-007 | Documentation des mécaniques | PARTIAL | `111P1` | website, sim | /gameplay ; docs/ de la simulation (GitHub) | — | P3 |
| W-008 | Documentation des statistiques | PARTIAL | `111P1` | website, analytics | /stats ; docs/metrics.md (GitHub) | — | P2 |
| W-009 | Glossaire | ABSENT | `00000` | website | glossaire développeur dans Project-s-docs seulement | — | P3 |
| W-010 | Comparaison des versions | ABSENT | `00000` | — | — | — | P2 |
| W-011 | Recherche globale | ABSENT | `00000` | — | /en/search → 404 ; aucun composant | — | P2 |
| W-012 | Autocomplétion | ABSENT | `00000` | — | — | — | P2 |
| W-013 | Tolérance aux fautes | ABSENT | `00000` | — | — | — | P2 |
| W-014 | Alias | ABSENT | `00000` | — | — | — | P2 |
| W-015 | Synonymes | ABSENT | `00000` | — | — | — | P2 |
| W-016 | Recherche multilingue | ABSENT | `00000` | — | — | — | P2 |
| W-017 | Actions rapides | ABSENT | `00000` | — | — | — | P2 |

### X — Developer Platform

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| X-001 | API publique | ABSENT | `00000` | — | /api, /api/v1, /openapi.json → 404 ; seule route de données : /matches/{id}/data/{file} | F7 | P3 |
| X-002 | Versionnement de l'API | ABSENT | `00000` | — | — | — | P3 |
| X-003 | Documentation OpenAPI | ABSENT | `00000` | — | 0 spécification OpenAPI | — | P3 |
| X-004 | Authentification (API) | ABSENT | `00000` | — | — | — | P3 |
| X-005 | Clés API | ABSENT | `00000` | — | — | — | P3 |
| X-006 | Scopes | ABSENT | `00000` | — | — | — | P3 |
| X-007 | Quotas | ABSENT | `00000` | — | — | — | P3 |
| X-008 | Rate limiting | PARTIAL | `211P1` | website | throttle:20,1 (Steam), throttle:120,1 (hub) | pas d'API à limiter | P3 |
| X-009 | SDK Rust | ABSENT | `00000` | — | — | — | P3 |
| X-010 | SDK TypeScript | ABSENT | `00000` | — | — | — | P3 |
| X-011 | SDK Python | ABSENT | `00000` | — | — | — | P3 |
| X-012 | Environnement de test (API) | ABSENT | `00000` | — | — | — | P3 |
| X-013 | Exemples | ABSENT | `00000` | — | — | — | P3 |
| X-014 | Accès aux données autorisées | ABSENT | `00000` | — | — | — | P3 |

### Y — Environnement créatif

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| Y-001 | Blender | INTEGRATED | `221R1` | studio, content | Project-s-studio config/manifest.toml (Blender 5.2.5) ; pipeline GLB de Project-s-content tools/asset-pipeline | Windows uniquement ; aucune CI ne l'exécute | P3 |
| Y-002 | Meshy | ABSENT | `00000` | studio | 0 occurrence | — | P3 |
| Y-003 | Tripo | PARTIAL | `21101` | studio | TripoSG (open source, image → 3D) ; 47,7 s, 5,8 Go de VRAM (docs/bilan.md) | TripoSG ≠ service Tripo ; forme sans texture | P3 |
| Y-004 | Microsoft TRELLIS2 | ABSENT | `00000` | studio | 0 occurrence | — | P3 |
| Y-005 | ArtCraft | ABSENT | `00000` | studio | 0 occurrence | — | P3 |
| Y-006 | MCP nécessaires | INTEGRATED | `21101` | studio | mcp-for-blender épinglé (config/sources.json) ; passerelle MCP (orchestrator/src/gateway.rs) | — | P3 |
| Y-007 | Skill Claude | INTEGRATED | `21101` | studio | skills/process-create, skills/process-stop | — | P3 |
| Y-008 | Commande /process-create | PARTIAL | `21101` | studio | skills/process-create/SKILL.md | essayée seulement jusqu'à la demande d'autorisation (docs/bilan.md) | P3 |
| Y-009 | Commande /process-stop | PARTIAL | `21101` | studio | skills/process-stop/SKILL.md | idem | P3 |
| Y-010 | Supervision des services | INTEGRATED | `22101` | studio | orchestrateur Rust (cf.exe) ; arrêt mesuré en 0,4 à 0,9 s | — | P3 |
| Y-011 | Interface web | INTEGRATED | `22101` | studio | dashboard Vite ; e2e ui.mjs | — | P3 |
| Y-012 | Gestion des rendus | INTEGRATED | `21101` | studio | workers de rendu | — | P3 |
| Y-013 | Génération de modèles | PARTIAL | `21101` | studio | modèle simple 3,6 s ; caisse avec LOD 18,6 s | — | P3 |
| Y-014 | Génération de textures | PARTIAL | `21101` | studio | TextureCraft 15,7 s ; SDXL | — | P3 |
| Y-015 | Création des maps | PARTIAL | `21101` | studio | mapkit/ ; carte « Halle » | aucun playtest humain | P3 |
| Y-016 | Validation des assets | PARTIAL | `211R1` | studio, content | contrôles automatiques ; ps-content-check | « caisse-ia-nettoyee » passe les contrôles avec un débris visible | P3 |
| Y-017 | Validation des collisions | PARTIAL | `111R1` | studio, content | métadonnées de collision du pipeline GLB | — | P3 |
| Y-018 | Export vers le moteur | INTEGRATED | `221R1` | content | GLB → Project-s-content → client | — | P3 |

### Z — Architecture et qualité technique

| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |
|---|---|---|---|---|---|---|---|
| Z-001 | Organisation multi-dépôts | DEPLOYED | `222P1` | docs | 15 dépôts ; ADR 0007 ; REPOSITORY_MAP.md ; tools/check_boundaries.py | dépôt hérité Projet-S-old ; ≈30 branches distantes obsolètes | P3 |
| Z-002 | Contrats versionnés | PARTIAL | `211R1` | protocol, docs | ps-types, ps-replay, ps-core-protocol taggés v0.1.1 | COMPATIBILITY_MATRIX.md non mise à jour pour GAME_PROTOCOL 2 ; versions croisées (F6) | P0 |
| Z-003 | Mutualisation (une physique, un format, un moteur de stats) | TESTED | `222P1` | sim, analytics, website | ps-lineup réutilise ps-sim ; .wasm = moteur natif ; analytics = re-simulation | doublons restants : DUPLICATION_REPORT.md | P1 |
| Z-004 | Instrumentation native | PARTIAL | `211R1` | analytics, sim | tout est déduit par re-simulation (collect.rs voit tout le Sim) | aucune télémétrie client (FPS, réseau, matériel) | P2 |
| Z-005 | Traitements asynchrones | ABSENT | `00000` | website | matches:sync chaque minute (cron Laravel) ; aucune file de jobs | — | P1 |
| Z-006 | Workers analytiques | ABSENT | `00000` | — | ps-analyze est une CLI lancée à la main (F3) | — | P0 |
| Z-007 | Workers de rendu | ABSENT | `00000` | — | — | — | P3 |
| Z-008 | Stockage des replays | PARTIAL | `110R1` | server | fichiers locaux --replays, jamais collectés | — | P0 |
| Z-009 | Stockage des assets | DEPLOYED | `222R1` | content | dépôt Git + releases | — | P3 |
| Z-010 | Cache | DEPLOYED | `221P1` | website | PublicPageCache ; Cache::remember (match.json) | — | P3 |
| Z-011 | Préagrégations | ABSENT | `00000` | website | agrégation à la requête (MetricAggregator) | — | P2 |
| Z-012 | Reprocessing (pipeline) | ABSENT | `00000` | — | voir domaine E | — | P2 |
| Z-013 | Migrations | DEPLOYED | `221P1` | website | 5 migrations Laravel (SQLite) | Core PostgreSQL prévu, inexistant | P3 |
| Z-014 | Sécurité | PARTIAL | `211R1` | server, netcode, website | UDP chiffré, CSP, Steam OpenID, revue des commandes d'entraînement ; crash distant corrigé (server#11) | serveur non authentifié (MITM) ; replays non signés ; serveur officiel obsolète (F1) | P1 |
| Z-015 | Permissions | PARTIAL | `111P1` | website, server | auth Laravel ; jeton admin du serveur | aucun rôle d'administration | P2 |
| Z-016 | Confidentialité | TESTED | `221P1` | website | stats privées par défaut, profil public opt-in (décision du 04/12) | aucune politique de confidentialité publiée | P1 |
| Z-017 | Tests unitaires | TESTED | `222P1` | all | #[test] : simulation 129, client 82, analytics 59, content 26, engine 20, protocol 19, server 10, netcode 8, studio 8, lab 7 ; site : 12 classes PHPUnit, 4 fichiers vitest | — | P1 |
| Z-018 | Tests d'intégration | TESTED | `221P1` | sim, analytics | replay, fidelity, golden | goldens dépendants du contenu local (audit du 04/12) | P1 |
| Z-019 | Tests E2E | TESTED | `221P1` | website, client | Playwright (lineups, matches, site) en CI ; autotest du client | aucun E2E client ↔ serveur officiel | P1 |
| Z-020 | Tests mathématiques | TESTED | `221P1` | analytics, sim | vecteurs partagés inference.json ; wilson_matches_reference_values ; welch_by_hand | — | P1 |
| Z-021 | Tests physiques | TESTED | `222P1` | sim | fidelity.rs | — | P1 |
| Z-022 | Benchmarks | TESTED | `211P1` | sim, lab, analytics | criterion ; lineup_bench ; Project-s-lab results/bench ; ps-analyze costs (coût par famille, docs/costs.md) | — | P1 |
| Z-023 | Optimisation CI/CD | DEPLOYED | `222P1` | docs | rust.yml v0.2.0 commun (docs/ci-performance.md) | Release Please en échec sur main pour infra et lab | P3 |
| Z-024 | Sauvegardes | PARTIAL | `101R0` | infra | docs/postgresql-backup.md | PostgreSQL inexistant ; SQLite du site sans sauvegarde documentée | P1 |
| Z-025 | Rollback | PARTIAL | `101R0` | infra | docs/rollback.md | jamais exercé | P2 |
| Z-026 | Documentation | PARTIAL | `211P1` | all | SCOPE, AGENTS, docs/ par dépôt | dérives : status.md (cartes « primitives »), replay-format.md (chemins game-sim), COMPATIBILITY_MATRIX.md | P2 |

## Métriques (catalogue de Project-s-analytics)

| Statut | Exigences |
|---|---:|
| ABSENT | 77 |
| TESTED | 82 |
| EXPERIMENTAL | 11 |

Liste complète : `MASTER_FEATURE_REGISTRY.csv` (kind = metric).

## Exigences atomiques des cahiers (granularité section)

| Statut | Exigences |
|---|---:|
| ABSENT | 1014 |
| PARTIAL | 2065 |
| CODE_ONLY | 10 |
| FRONTEND_READY | 86 |
| INTEGRATED | 26 |
| TESTED | 835 |
| DEPLOYED | 351 |
| EXPERIMENTAL | 147 |
| DATA_REQUIRED | 114 |
| BLOCKED | 63 |
| NOT_APPLICABLE | 500 |

Liste complète : `MASTER_FEATURE_REGISTRY.csv` (kind = spec_requirement).
