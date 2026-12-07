"""Audit data of 2026-12-07: every inventory requirement (domains A–Z), with
its status and the evidence behind it. Read by build_registry.py.

Line format (one requirement per line, `|`-separated):

    feature | STATUS | IGTDV | repos | evidence | gap [| complexity | priority]

IGTDV, one character each (independent fields, see MASTER_FEATURE_REGISTRY.md):
    I implementation  0 none · 1 partial · 2 complete for the requirement
    G integration     0 none · 1 partial (one layer missing) · 2 end to end
    T tests           0 none · 1 unit · 2 integration / e2e / fidelity
    D deployment      0 none · R in a published release (client, server, tag)
                      F front end in production without real data (empty or demo)
                      P in production, usable with real data
    V validation      0 none · 1 real run (bots, autotest, lab) · 2 humans / production

Repos are short names: client (Project-S), sim, server, netcode, protocol,
engine, content, analytics, website, infra, lab, studio, docs.
"""

STATUSES = [
    "ABSENT", "PLACEHOLDER", "PARTIAL", "CODE_ONLY", "BACKEND_READY", "API_READY",
    "FRONTEND_READY", "INTEGRATED", "TESTED", "DEPLOYED", "PRODUCTION_VALIDATED",
    "EXPERIMENTAL", "DATA_REQUIRED", "BLOCKED", "NOT_APPLICABLE",
]

# Facts shared by many lines, cited by key in evidence.
FACTS = {
    "F1": "Serveur officiel (VPS de prod, unité systemd project-s-server@duel1) : binaire 0.2.0-alpha.1 du 28/11/2026, contenu v0.2.0, GAME_PROTOCOL 1. Le client publié v0.1.0-alpha.10 est en GAME_PROTOCOL 2 (simulation v0.5.0) avec le contenu v0.6.1 : Project-s-server server.rs:400 refuse la connexion (protocole ou empreinte différents).",
    "F2": "Production du site = commit ccb1ea9 de Project-s-website (job deploy du CI vert du 04/12/2026), qui est aussi la tête de main.",
    "F3": "Production : /en/stats renvoie matches=[] et example=null ; aucun match analysé sur le serveur du site. Aucun dépôt n'écrit de Steam ID dans les replays (0 occurrence de « steam » dans client, serveur, simulation, protocole, analytics). Aucun pipeline replay → ps-analyze → site : MATCHES_PATH est alimenté à la main.",
    "F4": "Workflow « Game content » du site en échec pour v0.1.0-alpha.9 et alpha.10 (issues #14, #15) : capture « redline-vue-fps : no usable image ». Le site reste sur le contenu 0.5.0 (de_kovna absente, /en/maps/de_kovna → 404).",
    "F5": "robots.txt de production : « Disallow: / » ; meta robots « noindex, follow » (SITE_INDEXABLE=false, config/site.php:31).",
    "F6": "Versions croisées : client et serveur sur simulation v0.5.0 ; analytics sur v0.4.0 ; lab sur v0.3.1 et serveur v0.2.0 ; .wasm du site compilé depuis 444ec40 (non taggé) avec le contenu 0.5.0.",
    "F7": "Audit du 07/12 (avant la phase 1) : le Core (comptes, sessions, matchmaking, classement) n'existe pas : docs/planned/core.md. ps-core-protocol (446 lignes, 9 modules de types) n'a aucun consommateur hors de ses propres tests.",
    "F8": "Aucun joueur humain, aucun match humain enregistré pour l'analyse : tous les tests et fixtures sont des matchs de bots.",
    "F9": "Registre de métriques (Project-s-analytics registry.rs, catalogue v3) : 170 métriques, 82 tested, 11 experimental, 77 planned.",
    "F10": "Phase 2 (mise à jour du 07/12/2026, PR brouillon non fusionnées : analytics#7, website#16, server#15, Project-S#40) : analyse v4, 251 métriques (82 tested, 113 experimental, 22 needs_data, 34 planned) ; moteurs aim.rs, duel.rs, winprob.rs, info.rs, tactics.rs, models.rs, meta.rs ; tests tests/advanced.rs ; ingestion de bout en bout et retraitement 24/24 sur 24 matchs de bots simulés ; modèles win/duel experimental (bots). Rien n'est déployé. Suite (même jour) : 312 métriques (283 calculées), feature store, coût par famille, scores par cohorte, TIS v2, xD/WPA complétés, pression, comparaison historique ; avant : 301 métriques (270 calculées), sous-scores S-* (scores.rs), timeline annotée, méta étendue (rôles, versions, équilibrage, explorateur, classement), profils (radar, records, S-Consistency, S-Growth, comparaison).",
    "F11": "Phase 1 (07/12/2026, rien n'est fusionné ni déployé) : SforSkill/Project-s-core (privé, main 49d7f4d) : service HTTP ps-core-server, état journalisé JSONL, tickets Ed25519, crate ps-orchestrator ; 22 tests d'acceptance (crates/ps-core/tests/acceptance.rs), 4 tests HTTP, comparatif de classement (rating_compare.rs). Serveur de jeu : Project-s-server#17 (vérification des tickets, lien Core). Protocole : Project-s-protocol#5 (Allocation, PresenceReport). Smoke test Core <-> serveur : Project-s-docs tools/smoke_core_server.py, SMOKE OK. Aucun client ne parle encore au Core (Project-S#40 transmet seulement le ticket).",
}

# code: (domain name, default complexity, default priority, depends on domains, lines)
DOMAINS = {}

DOMAINS["A"] = ("Jeu et moteur", "M", "P2", [], """
Moteur Rust (client Bevy + crates de simulation) | DEPLOYED | 222R1 | client,sim,engine | Project-S crates/ps-client (16 064 lignes Rust), release v0.1.0-alpha.10 ; ADR 0001-rust-bevy ; CI verte 06/12 (3ca60e2) | client Linux construit en CI, jamais lancé par un humain
Simulation déterministe | DEPLOYED | 222R1 | sim,protocol | ps_types::DetMath (protocol#3) ; ps-sim-net tests replay ; goldens analytics recalculés avec DetMath | serveur officiel antérieur à DetMath (F1)
Simulation 128 Hz | DEPLOYED | 222P1 | server,sim | tick_rate=128 ; « 0 tick en retard en conteneur » (VALIDATION_REPORT.md) | serveur officiel en version obsolète (F1)
Physique | DEPLOYED | 222R1 | sim | ps-physics (world.rs, brush.rs, material.rs) | —
Collisions | DEPLOYED | 222R1 | sim | ps-physics brush.rs ; ADR 0002-collision ; test lob_over_the_wall_lands_behind_it | correspondance mesh visuel / collision non vérifiée automatiquement sur les cartes GLB
Hitboxes | DEPLOYED | 222R1 | sim,client | ps-hitreg ; client character/hitbox_fit.rs | cohérence hitbox / modèle visuel non mesurée par un test
Animations | DEPLOYED | 221R1 | engine,content,client | ps-engine-character anim.rs, clip.rs ; clips UAL retargetés (content#8, engine#2) | foot sliding et cadence non mesurés
Rendu 3D | DEPLOYED | 221R1 | client | ps-client world.rs, dressing.rs, sky.rs ; autotest 229,7 FPS moyen sur ps_citadel (page Technologie) | mesures en CI seulement, pas de matrice GPU
Textures et matériaux | DEPLOYED | 211R1 | client,content | ps-client textures.rs ; assets CC0 (ASSET_SOURCES) | palette de matériaux commune partielle ; aucun test
Gunplay (tir, dispersion en mouvement, dégâts) | DEPLOYED | 222R1 | sim | ps-weapons damage.rs, spread.rs, controller.rs | —
Recoil déterministe | DEPLOYED | 222R1 | sim | ps-weapons lib.rs « No random recoil » ; récupération exp.+lin. (sim#2) | calibrage « au ressenti » (weapons.toml)
Patterns d'armes | DEPLOYED | 222P1 | content,website | recoil_pattern par arme (content) ; RecoilPattern sur /arsenal | —
Counter-strafe | DEPLOYED | 222R1 | sim | ps-movement ; docs/movement.md (modes buffered et source) | —
Déplacements (air strafe, marches, pentes, accroupi) | DEPLOYED | 222R1 | sim | ps-movement controller.rs | —
Armes (couteau, pistolet, SMG, fusil, 2 fusils de précision) | DEPLOYED | 222R1 | sim,content | ps-weapons defs.rs ; content weapons.toml | —
Grenades (flash, fumigène, molotov, HE) | DEPLOYED | 211R1 | sim | ps-sim grenades.rs, smoke.rs (ADR 0004) | flash et molotov sans test dédié ; les bots ne lancent pas de grenades
Équipements (gilet, casque, kit) | DEPLOYED | 222R1 | sim | ps-rules ; prix [equipment] du contenu | —
Économie (récompenses, bonus de défaite, achats) | DEPLOYED | 222R1 | sim | ps-rules ; menu d'achat | —
Mode compétitif 5v5 | DEPLOYED | 222R1 | sim,client | ps-rules Mode ; 1 humain + 9 bots validé (Project-S docs/status.md) | jamais joué à 10 humains (F8)
Pose et désamorçage | DEPLOYED | 222R1 | sim | test bomb_plant_and_defuse | —
Gestion des rounds | DEPLOYED | 222R1 | sim | ps-rules | —
Prolongations (MR15/MR12/MR16 + OT) | DEPLOYED | 211R0 | sim | ps-rules | aucun match complet joué ; pas de test bout en bout des prolongations
Personnages liquides stylisés | DEPLOYED | 221R1 | engine,client | ps-engine-character liquid.rs ; ADR 0005 ; client#37 | pas observé en multijoueur humain
Maps compétitives (de_foundry, de_kovna, ps_citadel) | DEPLOYED | 221R1 | content,client | Project-s-content v0.6.1 (de_kovna, content#14) | Foundry : spawns adverses en vue directe à 2400 u, 34 nœuds < 56 u de dégagement (studio docs/bilan.md) ; aucun playtest humain ; de_kovna absente du site (F4)
Maps d'entraînement (aim_redline_ps, ps_aim_duel, ps_duel_lab, ps_training_lab) | DEPLOYED | 221R1 | content | Project-s-content maps/ | —
Direction artistique semi-réaliste | PARTIAL | 111R0 | content,engine | DA documentée hybride SUPERHOT/Splatoon (ADR 0005) ; assets CC0 Kenney/Quaternius | contradiction « semi-réaliste » (demande) / DA stylisée (décision) : arbitrage requis | M | P2
Gestion et versionnement des assets | DEPLOYED | 222R1 | content | manifeste d'intégrité, GameData::fingerprint, ASSET_SOURCES, releases v0.1.0→v0.6.1 | —
Commandes de console | DEPLOYED | 221R1 | client | console/commands.rs (≈50 commandes et cvars), console/tests.rs | commandes d'entraînement : domaine T
Bots (navigation, achats, objectifs) | DEPLOYED | 211R1 | sim | ps-sim bots/ (perception, aim, team) | pas de grenades, pas de tactique d'équipe
Viewmodel et armes texturées | DEPLOYED | 211R1 | client | character/weapon_glb.rs (client#33) | —
Sons enregistrés et réglages audio | DEPLOYED | 211R1 | client | audio.rs ; assets/sounds/SOURCES.md | son positionnel non vérifié
Ragdoll | DEPLOYED | 201R0 | client | character/ragdoll.rs (client#33) | aucun test
Client Linux | EXPERIMENTAL | 201R1 | client | archive Linux publiée ; lancée par le workflow de captures du site | jamais lancée par un humain
""")

DOMAINS["B"] = ("Netcode et matchmaking", "L", "P1", ["A"], """
Serveurs autoritatifs | TESTED | 222R1 | server | Project-s-server v0.3.0 (release + image ghcr.io) ; 10 tests | la production officielle tourne une version incompatible avec le client publié (F1) | S | P0
Prédiction client | DEPLOYED | 222R1 | sim,client | ps-sim-net predict.rs | —
Réconciliation | DEPLOYED | 221R1 | sim,client | ps-sim-net predict.rs | —
Interpolation / extrapolation bornée | DEPLOYED | 221R1 | client | ps-netclient | validée en laboratoire seulement
Lag compensation | DEPLOYED | 222R1 | sim,server | ps-hitreg (rembobinage borné) | —
Gestion du jitter | DEPLOYED | 211R1 | client,lab | ps-netclient ; Project-s-lab netlab | —
Gestion des pertes de paquets | DEPLOYED | 211R1 | netcode,lab | ps-transport linksim.rs ; 60 exécutions du labo réseau | variantes B et C non départagées
Échange sécurisé des clés (UDP chiffré) | DEPLOYED | 222R1 | netcode | ps-transport crypto.rs ; curve25519-dalek 5.1.0 (RUSTSEC-2026-0620 corrigé) | serveur non authentifié par clé longue durée : MITM possible (server docs/security.md) | M | P1
Authentification des joueurs | API_READY | 21200 | core,server | F11 ; code d'appareil (jeu <-> navigateur), POST /v1/service/login pour le site (Steam OpenID), refresh tokens à rotation et détection de réutilisation ; tests device_flow_links_the_game_to_a_browser_session, stolen_refresh_token_revokes_the_session | le client ne s'authentifie pas encore auprès du Core ; site non relié | XL | P1
Sessions de jeu (tickets) | API_READY | 21200 | core,server,protocol | F11 ; émis par le Core (Ed25519), vérifiés par le serveur (signature, serveur, match, équipe, expiration, ticket le plus récent seul) ; test official_match_follows_the_core_allocation | client : Project-S#40 non fusionnée ; aucune partie de bout en bout avec un vrai client | L | P1
Reconnexion | API_READY | 21200 | core,server,client | F11 ; le Core garde la place du joueur et délivre un nouveau ticket ; le serveur signale départ et retour (PresenceReport) ; client : commandes reconnect/retry | le client ne redemande pas de ticket au Core | M | P2
Restauration des sessions | API_READY | 21200 | core | F11 ; sessions et refresh tokens rejoués depuis le journal ; tests restart_replays_without_duplicates, refresh_reuse_revocation_survives_restart | pas de client | L | P2
Files d'attente | API_READY | 21200 | core,protocol | F11 ; POST/DELETE /v1/queue, entrées bornées, refus INCOMPATIBLE_VERSION ; test queue_input_is_bounded ; smoke test | pas de client | L | P1
Matchmaking | API_READY | 21200 | core | F11 ; matchmaking.rs (mode, région, ping, cartes communes, élargissement progressif), confirmation et ready check ; docs/matchmaking.md ; test full_player_journey | aucun joueur réel, paramètres non calibrés | XL | P1
Algorithme d'équilibrage des équipes | API_READY | 21200 | core | F11 ; balance.rs (groupes indivisibles, écart minimal entre équipes) ; docs/matchmaking.md | non calibré sur des joueurs réels | M | P1
MMR | API_READY | 21200 | core | F11 ; rating.rs Weng–Lin (μ, σ) ; docs/rating.md ; comparatif rating_compare.rs | pas de données réelles | M | P1
Elo | NOT_APPLICABLE | 20200 | core | F11 ; Elo comparé puis écarté au profit de Weng–Lin (docs/rating.md, rating_compare.rs) | — | M | P1
Rangs | API_READY | 21200 | core | F11 ; rating.rs (rang dérivé de l'estimation prudente) | pas d'affichage client ni site | M | P2
Saisons | API_READY | 21200 | core | F11 ; saisons dans state.rs et l'API | invalidation d'un match d'une saison précédente non gérée | M | P3
Classements | API_READY | 21200 | core | F11 ; GET /v1/leaderboard ; test invalidation_restores_ratings | pas de cache ; site non relié | M | P2
Groupes de joueurs (party) | API_READY | 21200 | core,protocol | F11 ; invitations (16 au plus), chef de groupe ; test party_premade_queues_together | pas de client | L | P2
Premades | API_READY | 21200 | core | F11 ; groupe mis en file ensemble, équipe indivisible ; test party_premade_queues_together | — | M | P3
Allocation des serveurs | API_READY | 21200 | core,server,protocol | F11 ; ps-orchestrator (placement idempotent, compatibilité des versions), allocation dans la réponse au heartbeat ; tests outdated_server_is_never_allocated, lost_server_aborts_and_frees_players ; smoke test | Agones non intégré ; pas de démarrage d'instances | L | P2
Gestion des abandons | API_READY | 21200 | core,server | F11 ; abandon signalé par le serveur, délai de pénalité, perte adoucie pour les coéquipiers ; test abandon_cooldown_and_softened_loss | — | M | P2
Annulation des matchs | API_READY | 21200 | core | F11 ; refus ou ready check manqué : remise en file et pénalité ; serveur perdu : match interrompu ; tests ready_check_failure_requeues_and_penalizes, lost_server_aborts_and_frees_players | — | M | P2
Validation des résultats | API_READY | 21200 | core,server,protocol | F11 ; résultat accepté seulement du serveur alloué, pour un match en cours, une seule fois ; test no_score_before_the_match_starts | résultat non signé par le serveur (secret partagé seulement) | M | P1
Protection contre le boosting | PARTIAL | 21100 | core | F11 ; écart de niveau borné dans un groupe classé (matchmaking.rs), signal de rencontres répétées (state.rs) | ni revue automatique ni sanction | L | P3
Intégrité compétitive (anti-triche, sanctions) | PARTIAL | 11200 | core,server,protocol | autorité serveur ; ps-visibility ; F11 sanctions hiérarchisées et journal d'audit (tests ban_revokes_sessions_and_blocks_tickets, moderator_cannot_sanction_staff_or_lift_admin_sanctions) | aucun anti-triche client (docs/planned/anticheat.md) | XL | P2
Visibilité prédictive (anti-wallhack serveur) | DEPLOYED | 222R1 | server | crate ps-visibility | —
API d'administration du serveur | DEPLOYED | 222P1 | server | /health, /metrics, /status, /command ; jeton Bearer temps constant ; tests 401 | —
Liste de serveurs | ABSENT | 00000 | — | Project-S status.md, limite 6 | — | M | P2
""")

DOMAINS["C"] = ("Site officiel", "S", "P2", [], """
Refonte graphique | DEPLOYED | 222P1 | website | docs/DESIGN_SYSTEM.md, UI_GUIDELINES.md ; production (F2) | —
Navigation cohérente | DEPLOYED | 222P1 | website | en-tête : Gameplay, Arsenal, Lineups, Maps, Statistiques, Technologie, Développement, Roadmap, Communauté, Téléchargement, Espace joueur | lien legacy /en/player (301) dans le HTML ; /en/app/stats → 404 | S | P3
Présentation du gameplay | DEPLOYED | 222P1 | website | /en/gameplay | —
Vidéos du véritable jeu | ABSENT | 00000 | website | aucune vidéo servie ; captures CI seulement (website#3) | — | M | P2
Arsenal | DEPLOYED | 222P1 | website,content | /en/arsenal : WeaponCompare, RecoilPattern, WallbangCalculator | données du contenu 0.5.0 (F4)
Maps | DEPLOYED | 212P1 | website,content | /en/maps et /en/maps/{id} (6 cartes), plan MapPlan | de_kovna absente (F4) | S | P1
Technologies | DEPLOYED | 222P1 | website | /en/technology : mesures autotest, labo réseau | —
Roadmap | DEPLOYED | 221P1 | website | /en/roadmap : statuts sans dates | statuts tenus à la main, non reliés à ce registre | S | P3
Devlogs | DEPLOYED | 222P1 | website | 3 articles FR/EN | dernier du 01/12 ; rien sur analytics, lineups, replays | S | P3
Changelog | DEPLOYED | 211P1 | website | notes de la dernière release (API GitHub) | pas de page d'historique | S | P3
Téléchargement | DEPLOYED | 222P1 | website | /en/download : client alpha.10 Windows/Linux, SHA-256, serveur v0.3.0 | aucun avertissement d'incompatibilité avec le serveur officiel (F1) | S | P0
Launcher | ABSENT | 00000 | — | docs/planned/launcher.md | — | L | P2
Mises à jour automatiques du jeu | ABSENT | 00000 | client | aucun mécanisme | — | L | P2
Statut des serveurs | ABSENT | 00000 | website | aucune route (routes/web.php) | — | M | P2
Nombre de joueurs | ABSENT | 00000 | website | — | — | M | P3
Onboarding | PARTIAL | 111P1 | website,client | instructions de /download ; QUICKSTART.md | pas de parcours guidé | S | P2
FR/EN | DEPLOYED | 222P1 | website | lang/en, lang/fr ; TranslationsParityTest | —
Thèmes (clair/sombre) | ABSENT | 00000 | website | aucun sélecteur dans components/layout | — | S | P3
Responsive | DEPLOYED | 222P1 | website | menu mobile ; e2e site.spec.ts | pas de mesure Lighthouse publiée
SEO technique (meta, canonical, hreflang) | DEPLOYED | 222P0 | website | app/Seo/Seo.php ; canonical et hreflang en production | désactivé par la configuration (F5) | S | P1
Sitemap | DEPLOYED | 222P0 | website | /sitemap.xml : 52 URL | publié alors que robots.txt interdit tout (F5) ; sans /stats ni de_kovna | S | P2
Robots.txt | DEPLOYED | 222P0 | website | SitemapController::robots | « Disallow: / » en production (F5) : décision à confirmer | S | P1
Données structurées | DEPLOYED | 211P1 | website | JSON-LD Organization, WebSite, VideoGame | pas de test de validation schema.org
Open Graph | DEPLOYED | 211P1 | website | og:* et twitter:* | une seule image par défaut pour toutes les pages | S | P3
Pages indexables | BLOCKED | 220P0 | website | F5 | décision : SITE_INDEXABLE=true | S | P1
Partage des performances | PARTIAL | 110F0 | website | profil public opt-in /players/{steamId} | aucune donnée (F3) ; pas d'image de partage | M | P2
Analytics respectueux de la vie privée | ABSENT | 00000 | website | aucun outil (Plausible, Umami, Matomo) | — | S | P2
Suivi des conversions | ABSENT | 00000 | website | — | dépend de l'analytics du site | S | P3
Intégrations communautaires | PARTIAL | 111P1 | website | /en/community : GitHub uniquement | ni Discord ni forum | S | P3
Automatisation des contenus (release → site) | PARTIAL | 221P1 | website | game-content.yml, captures CI (website#3), ProjectFeed | bloquée depuis alpha.9 (F4) | S | P0
En-têtes de sécurité (CSP nonce, HSTS, frame-ancestors) | DEPLOYED | 222P1 | website | réponse de production ; SecurityHeaders.php ; SeoAndSecurityTest | —
""")

DOMAINS["D"] = ("Ultimate Analytics Engine", "M", "P1", ["H"], """
Statistiques générales (K, D, A, ADR, KAST, HS %, K/D, survie, MVP) | TESTED | 221F1 | analytics,website | general 24/24 tested (F9) ; recalcul indépendant de 36 valeurs sur la fixture, 0 écart (evidence/independent-recompute-fixture.txt) | aucune donnée réelle en production (F3) | M | P0
Aim — précision (premier tir, tête, précision) | TESTED | 221F1 | analytics | aim/precision 5 tested, 2 planned | —
Acquisition (réaction, temps jusqu'aux dégâts) | EXPERIMENTAL | 222F1 | analytics | F10 ; aim.rs engagements, médiane de Kaplan–Meier (temps censurés) | seuils non calibrés (F8)
Flick | EXPERIMENTAL | 22201 | analytics,website | F10 ; aim::flicks (300/60 °/s), dépassement/arrêt court ; tests aim::tests | seuils non calibrés (F8) | M | P1
Tracking | EXPERIMENTAL | 22201 | analytics | F10 ; aim::tracking (retard par décalage optimal, micro-ajustements) | seuils non calibrés (F8) | M | P1
Crosshair Placement | EXPERIMENTAL | 211F1 | analytics | crosshair : 4 tested, 3 experimental, 3 planned | pré-visée sans modèle de visibilité complet
Recoil | EXPERIMENTAL | 222F1 | analytics | F10 ; aim::shot_errors, sprays : compensation, vertical/horizontal, surcompensation, transferts | — | M | P2
Movement | TESTED | 221F1 | analytics | movement : 12 tested, 1 experimental, 4 planned | peek et routes non mesurés
Positioning | EXPERIMENTAL | 11101 | analytics | F10 ; isolement, exposition multiple, espacement (positioning.nearest_teammate_distance), hauteur | pas de zones nommées (navmesh) | L | P2
Duel Efficiency | DATA_REQUIRED | 222F1 | analytics,website | F10 ; duel.rs (duels, matrice), xD/DAE avec modèle duel | modèle experimental : 200 matchs humains requis (F8)
Opening | TESTED | 221F1 | analytics | opening/entry 4 tested | —
Trading | EXPERIMENTAL | 222F1 | analytics | F10 ; réaction à l'échange censurée, faisabilité par ligne de vue | — | M | P2
Utility | TESTED | 211F1 | analytics | utility : 7 tested, 3 planned | fumée : aucune métrique calculée
Economy | TESTED | 211F1 | analytics | economy : 7 tested, 2 planned ; correctif money_spent=0 (analytics#2) | —
Clutch | DATA_REQUIRED | 222F1 | analytics | F10 ; xC ; deltas de pression visée/mouvement/décision (sans modèle, joueur comparé à lui-même) | modèle win experimental (F8)
Game Sense | EXPERIMENTAL | 21201 | analytics | F10 ; info.rs (vu, mémoire 3 s, équipe 2 s, son) | hypothèse d'information partagée non vérifiable | L | P2
Decision Making | DATA_REQUIRED | 11101 | analytics | F10 ; menaces ignorées, décisions évaluées par modèle limité ; Decision Regret « indéterminé » sans données | contrefactuel joueur non branché (F8) | L | P2
Awareness | EXPERIMENTAL | 21201 | analytics | F10 ; info.rs : son reconstitué depuis les portées du serveur ; causes « awareness » | — | L | P2
Space Creation | EXPERIMENTAL | 11101 | analytics | F10 ; tactics::space (sans zones) | navmesh absente | L | P2
Teamplay | EXPERIMENTAL | 22201 | analytics,website | F10 ; TIS (tactics::interference), non accusatoire | — | L | P2
Communication | ABSENT | 00000 | — | teamplay/comms planned ; ni chat vocal ni ping dans le jeu | aucun canal instrumenté | L | P3
Objectives | EXPERIMENTAL | 21201 | analytics | F10 ; poses, désamorçages, post-plant | — | S | P1
Adaptability | EXPERIMENTAL | 21201 | analytics | F10 ; KAST après défaite / victoire / série (formulas::kast_after_a_loss_a_win_and_a_losing_streak) | — | M | P3
Predictability | EXPERIMENTAL | 21201 | analytics | F10 ; morts et kills au même endroit (indicateur indirect, 400 u) | navmesh pour des positions nommées | M | P3
Consistency | TESTED | 221F1 | analytics | general/consistency 2 tested | —
Win Impact | DATA_REQUIRED | 22201 | analytics,website | F10 ; WPA conservée (Shapley exact), test wpa_is_conserved_round_by_round | modèle win experimental (F8) | L | P2
Technical Performance | ABSENT | 10000 | analytics | technical : 4 planned ; pas de télémétrie client dans le replay | — | M | P2
Learning & Progression | EXPERIMENTAL | 22201 | website | F10 ; S-Growth (Theil–Sen + intervalle de Sen) côté serveur, PlayerScoresTest | — | M | P2
Contexte des kills (distance, pénétration, fumée, flash) | TESTED | 221F1 | analytics | kills : 10 tested | —
Usage des armes | TESTED | 221F1 | analytics | weapons/usage 2 tested | —
Couverture 300–500 métriques | PARTIAL | 21100 | analytics | F10 : 301 déclarées dont 270 calculées, sans doublon (catalogue généré, matrice de traçabilité) | 31 prévues bloquées (navmesh, télémétrie client, communications, données humaines) | XL | P1
""")

DOMAINS["E"] = ("Algorithmes propriétaires", "L", "P2", ["D", "H"], """
Metric Registry | TESTED | 221F1 | analytics,website | registry.rs (2 253 lignes) ; catalog.json ; App\\Stats\\Catalog ; 0 identifiant dupliqué | — | M | P1
Model Registry | EXPERIMENTAL | 22201 | analytics,website | F10 ; models.rs (data_required/experimental/validated), ps-analyze models fit|drift ; statut affiché sur la page de match | aucun modèle validé (F8) | M | P2
Widget Registry | TESTED | 221F1 | website | resources/hub/widgets.json (11 types) ; App\\Hub\\WidgetRegistry ; HubTest | aucun type lineup ni expérience | S | P2
Feature Store | TESTED | 22201 | analytics | F10 ; features.rs : features.json écrit à l'ingestion, relu par models fit|drift --features (sans re-simulation), fichiers périmés détectés ; advanced::metamorphic_meta_and_feature_store | non déployé | L | P3
Data Quality Engine | TESTED | 221F1 | analytics,website | quality.rs ; data_quality_rules ; affiché (MatchIntelligence) | pas de quarantaine
Data Lineage | TESTED | 211F0 | analytics | lineage_finds_stale_analyses ; champ lineage de match.json | non exploité par le site
Visibility Engine (analytics) | PARTIAL | 211F1 | analytics,sim | F10 ; info.rs unifie vue, mémoire, son | fumée et FOV perceptif non pris en compte | L | P2
Reconstruction temporelle | TESTED | 222F1 | analytics,sim | re-simulation tick à tick (collect.rs) ; final_state_hash vérifié | —
Interaction Detection Engine | EXPERIMENTAL | 212F1 | analytics | F10 ; duels, engagements, changements de cible, incidents d'équipe | peek et rotation non détectés | L | P2
Aim Reconstruction | TESTED | 222F1 | analytics | F10 ; aim.rs, atan2, décomposition visée/recul/dispersion (ShotError) ; tests advanced.rs | — | M | P2
Flick Detection | EXPERIMENTAL | 21201 | analytics | F10 ; aim::flicks | seuils non calibrés | M | P1
Tracking (algorithme) | EXPERIMENTAL | 21201 | analytics | F10 ; aim::tracking | — | M | P1
Recoil Reconstruction | TESTED | 222F1 | analytics | F10 ; compensation idéale vs réelle (aim::sprays) | — | M | P2
Movement Analytics | TESTED | 221F1 | analytics | movement 12 tested | —
Positioning Intelligence | ABSENT | 00000 | — | aucune zone ni navmesh | — | XL | P2
Duel Detection | TESTED | 222F1 | analytics | F10 ; duel.rs ; test duel_winners_killed_the_other | — | M | P2
Trading Intelligence | EXPERIMENTAL | 212F1 | analytics | F10 ; faisabilité de l'échange par ligne de vue | — | M | P2
Space Creation (algorithme) | EXPERIMENTAL | 11101 | analytics | F10 ; tactics::space | navmesh absente | L | P3
Utility Intelligence | PARTIAL | 111F1 | analytics | flash : ennemis aveuglés, durée ; fumée non analysée | — | M | P2
Economy Intelligence | PARTIAL | 211F1 | analytics | economy/buys, efficiency | economy/decisions planned | M | P2
Information State Engine | EXPERIMENTAL | 21201 | analytics | F10 ; info.rs InfoIndex | — | XL | P3
Decision Intelligence | DATA_REQUIRED | 11101 | analytics | F10 ; modèle win_limited (information de l'interface) | F8 | XL | P3
Counterfactual Analysis | EXPERIMENTAL | 222F1 | sim,analytics,website | ps-sim-net branch.rs (divergence déterministe) ; whatif.rs ; « Et si ? » (website#13) | bots uniquement
Death Cause Analysis | EXPERIMENTAL | 22201 | analytics,website | F10 ; tactics::death_causes, multi-facteurs avec preuves, « undetermined » sans preuve | confiance = force de règle, non calibrée | L | P2
Adaptability Engine | EXPERIMENTAL | 21201 | analytics | F10 ; adapt.* (stats.rs, extra/adv) | — | L | P3
Teamplay Intelligence | EXPERIMENTAL | 21201 | analytics | F10 ; TIS | — | L | P3
Learning Engine | PARTIAL | 11101 | website | F10 ; S-Growth | pas de transfert entraînement → match | L | P3
Technical Performance Engine | ABSENT | 00000 | — | pas de FPS, ping ni pertes dans le replay | — | M | P2
Query Planner | TESTED | 221F1 | website | App\\Hub\\HubQuery ; useHubData (dédoublonnage) | agrégation PHP à la requête
Normalisation contextuelle | EXPERIMENTAL | 22201 | analytics | F10 ; sous-scores relatifs au lobby du match (scores.rs) | référence = population de la pool quand les données humaines existeront | M | P2
Intervalles d'incertitude | TESTED | 221F1 | analytics,website | inference.rs ; App\\Stats\\Inference ; vecteurs partagés tests/vectors/inference.json | —
Calibration | DATA_REQUIRED | 22101 | analytics | F10 ; Brier, log loss, AUC, pente/ordonnée, bootstrap par match, scores par cohorte (carte) | aucune donnée humaine (F8) | L | P2
Reprocessing historique | TESTED | 22201 | analytics | F10 ; ps-analyze ingest reprocess --all (24/24) | non déployé | M | P2
Gestion du cold start | EXPERIMENTAL | 21201 | analytics,website | F10 ; S-Rating 0.2 rétréci (a priori 10 rounds), minimums d'échantillon (5 matchs constance, 8 progression), fiabilité affichée | — | M | P3
Détection des dérives | EXPERIMENTAL | 21101 | analytics | F10 ; models drift (PSI, Brier) | — | M | P3
Protection contre le farming | EXPERIMENTAL | 21101 | analytics | F10 ; S-Rating 0.2 : kill de farm = 0,5 ; identité vérifiée requise pour l'officiel | — | M | P2
""")

DOMAINS["F"] = ("Scores et modèles", "L", "P2", ["D", "E"], """
S-Rating | EXPERIMENTAL | 222F1 | analytics,website | F10 ; rating.rs 0.2-uncalibrated : borné, sans double comptage, anti-farm, rétréci (10 rounds) | poids non ajustés (F8) | M | P1
S-Aim | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs (7 composantes, relatif au lobby), radar du profil | non calibré | M | P2
S-Movement | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs | non calibré | M | P2
S-Position | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs | sans navmesh | M | P3
S-Impact | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs (sans modèle) | — | M | P2
S-Decision | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs | — | M | P3
S-Space | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs | — | M | P3
S-Team | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs | — | M | P3
S-Awareness | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs ; absent quand tout le lobby vaut 0 (bots) | — | M | P3
S-Utility | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs | — | M | P2
S-Economy | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs | — | M | P3
S-Adapt | EXPERIMENTAL | 22201 | analytics,website | F10 ; scores.rs | — | M | P3
S-Consistency | EXPERIMENTAL | 22201 | website | F10 ; 1 − MAD/médiane du S-Rating 0.2 par match (PlayerScores) | — | M | P3
S-Growth | EXPERIMENTAL | 22201 | website | F10 ; pente de Theil–Sen pour 10 matchs, intervalle de Sen | — | M | P3
Expected Duel — xD | DATA_REQUIRED | 22201 | analytics | F10 ; modèle duel (12 variables), xD symétrisé ; exécution (DAE/duel), avantage perdu, sélection, conversions favorable/défavorable | experimental (bots) | L | P2
Expected Round — xR | DATA_REQUIRED | 22201 | analytics,website | F10 ; modèle win (9 variables) | experimental (bots) | L | P2
Expected Clutch — xC | DATA_REQUIRED | 22201 | analytics | F10 ; expected_clutches | experimental (bots) | L | P3
Win Probability Added — WPA | DATA_REQUIRED | 22201 | analytics,website | F10 ; WPA conservée, Shapley exact ; valeurs espace, économique (marginale), enablement, contribution au-dessus du lobby (somme nulle testée) | experimental (bots) | L | P2
Duel Above Expected — DAE | DATA_REQUIRED | 21201 | analytics | F10 ; Σ(issue − xD) | experimental (bots) | M | P3
Teammate Interference Score — TIS | EXPERIMENTAL | 22201 | analytics,website | F10 ; tactics::interference : ligne de tir, blocage, angle redondant, flash alliée, mauvais espacement, exposition prématurée (TIS v2) ; n'accuse personne ; formulas::pressure_spacing_overlap_and_counter_strafe | seuils non calibrés | L | P3
Decision Regret — DR | DATA_REQUIRED | 10100 | analytics | F10 ; « indéterminé » tant que le contrefactuel joueur et les données manquent | F8 | XL | P3
Death Cause Analysis — DCA | EXPERIMENTAL | 22201 | analytics,website | F10 ; 10 facteurs avec preuves | — | L | P2
""")

DOMAINS["G"] = ("Profils et analyses des matchs", "M", "P1", ["D", "N"], """
Profils publics | FRONTEND_READY | 221F0 | website | /{locale}/players/{steamId} (opt-in) ; PlayerSpaceTest | aucune donnée liable (F3) | M | P0
Profils privés (espace joueur) | FRONTEND_READY | 222F1 | website | /{locale}/app ; Steam OpenID (redirection vérifiée en production) ; mode démo (24 matchs de bots) | aucune donnée réelle (F3) | M | P0
Historique des matchs | FRONTEND_READY | 221F1 | website | MatchList, /app/matches/{id} | idem
Comparaison des joueurs | TESTED | 222F1 | website | F10 ; /players/{a}/vs/{b} (profils publics, radar superposé), PlayerSpaceTest | — | M | P2
Radar de compétences | TESTED | 22201 | website | F10 ; PlayerScores::radar, composant Radar | — | S | P2
Progression | TESTED | 222F1 | website | F10 ; S-Growth + comparaison historique (10 derniers matchs contre les 10 précédents, intervalles disjoints) | — | S | P2
Records | TESTED | 22201 | website | F10 ; PlayerScores::records (échantillon minimal) | — | S | P3
Scoreboards personnalisables | PARTIAL | 111F1 | website | scoreboard de la page match | colonnes fixes | S | P3
Statistiques par round | TESTED | 221F1 | analytics,website | rounds[] de match.json | —
Timeline | TESTED | 222F1 | analytics,website | F10 ; timeline.rs, test advanced::timeline_states_facts_and_swings_need_a_model ; MatchAdvanced | — | M | P2
Heatmaps | EXPERIMENTAL | 22201 | analytics,website | F10 ; cellules comptées par l'analyse, rendues en SVG (MatchAdvanced.tsx) | — | M | P2
Matrice des duels | TESTED | 22201 | analytics,website | F10 ; adv::duel_matrix ; test advanced.rs | — | S | P2
Probabilité de victoire | DATA_REQUIRED | 22201 | analytics,website | F10 ; courbe par round avec statut du modèle | experimental (bots) | L | P2
Analyses détaillées | TESTED | 221F1 | website,analytics | detail.rs ; DetailSections.tsx ; detail.test.ts | —
Diagnostics (coach) | TESTED | 221F1 | analytics,website | coach.rs (6 règles) ; coach.test.ts | non calibré
Highlights | TESTED | 211F1 | analytics,website | highlights.rs | pas de clip
Liens vers les événements sources | PARTIAL | 111F1 | website | le replay se positionne au tick d'un événement | pas d'URL partageable par événement | S | P2
Page de match publique (vitrine) | FRONTEND_READY | 221F0 | website | /{locale}/matches/{id} ; e2e matches.spec.ts | aucun match en production (example=null) | S | P1
""")

DOMAINS["H"] = ("Replays", "M", "P1", ["A"], """
Enregistrement automatique | DEPLOYED | 222R1 | server,client | ps-server --replays ; serveur embarqué → <config>/replays | pas de collecte centrale (F3) | M | P0
Format natif versionné (.psrp) | DEPLOYED | 222R1 | protocol,sim | Project-s-protocol docs/replay-format.md : « PSRP » + version, trames FNV-1a | doc obsolète (chemins crates/game-sim) ; fichiers non signés | S | P3
Snapshots (état) | PARTIAL | 211R0 | sim | entrées enregistrées, état reconstruit par re-simulation | — | S | P3
Keyframes | TESTED | 221F0 | sim | ps-sim-net branch.rs (MAX_KEYFRAMES 512, en mémoire) | non persistées | S | P3
Deltas | NOT_APPLICABLE | 00000 | — | format par entrées : aucun delta d'état à stocker | —
Compression | ABSENT | 00000 | protocol | aucune compression des trames | — | S | P3
Index temporels | ABSENT | 00000 | — | seek par re-simulation | — | S | P3
Replay 2D | FRONTEND_READY | 222F1 | website,analytics | ReplayViewer.tsx (665 lignes), format PSWR | aucun match en production (F3)
Replay 3D texturé | ABSENT | 00000 | website | Scene3D.tsx : capsules et cônes, sans modèles ni textures | — | XL | P2
Vue première personne | ABSENT | 00000 | — | — | — | M | P2
Vue troisième personne | PARTIAL | 110F0 | website | suivi d'un joueur + OrbitControls | — | S | P3
Caméra libre | FRONTEND_READY | 211F0 | website | OrbitControls | —
Vue aérienne | FRONTEND_READY | 221F0 | website | replay 2D vue de dessus | —
Suivi des joueurs | FRONTEND_READY | 211F0 | website | prop follow | —
Suivi des équipements | PARTIAL | 110F0 | website | grenades affichées | arme tenue non affichée | S | P3
Trajectoires | PARTIAL | 110F0 | website | trajectoires de grenades | pas de traces de balles | S | P3
Impacts | ABSENT | 00000 | — | — | — | S | P3
Hitboxes (replay) | ABSENT | 00000 | — | — | — | M | P3
Dégâts (replay) | PARTIAL | 110F0 | website | damage.json, ShotAnalyzer | — | S | P3
Cônes de vision | PARTIAL | 110F0 | website | « nez » directionnel | pas de FOV réel | S | P3
Timeline commune 2D/3D | FRONTEND_READY | 211F0 | website | tickRef partagé | —
Sélection des rounds | FRONTEND_READY | 221F0 | website | rNN.pswr par round | —
Sélection des événements | PARTIAL | 110F0 | website | saut aux kills | — | S | P3
Annotations | ABSENT | 00000 | — | — | — | M | P3
Notes (replay) | ABSENT | 00000 | — | — | — | S | P3
Marqueurs | ABSENT | 00000 | — | — | — | S | P3
Favoris (replay) | ABSENT | 00000 | — | — | — | S | P3
Collections (replay) | ABSENT | 00000 | — | — | — | S | P3
Playlists | ABSENT | 00000 | — | — | — | S | P3
Clips | ABSENT | 00000 | — | — | — | M | P3
Highlights automatiques | TESTED | 211F1 | analytics | highlights.rs | non montés en clip
Export vidéo | ABSENT | 00000 | — | 0 occurrence ffmpeg / MediaRecorder | — | L | P3
Partage (replay) | ABSENT | 00000 | — | pas de lien horodaté | — | S | P2
Rétention | ABSENT | 00000 | server | aucune purge | — | S | P3
Lecteur de replay dans le client | ABSENT | 00000 | client | Project-S status.md, limite 1 | — | L | P2
""")

DOMAINS["I"] = ("Replay & Retry", "L", "P2", ["H", "T"], """
Reprise d'une situation réelle | PARTIAL | 210F0 | sim | branch.rs : seek au hash près | aucun chargement dans le client
Restauration d'un état jouable | PARTIAL | 210F0 | sim | seeking_reproduces_the_recording | non jouable par un humain
Checkpoints | TESTED | 221F0 | sim | keyframes de branch.rs | —
Branching Replay Engine | TESTED | 222F1 | sim | ps-sim-net::branch ; 2 tests de divergence ; plafonds anti-replay hostile | —
Ghost Replay | ABSENT | 00000 | — | — | — | M | P3
Reactive Bots | ABSENT | 00000 | — | — | — | L | P3
Behaviour Simulation | ABSENT | 00000 | — | — | — | XL | P3
Scenario Variations | ABSENT | 00000 | — | — | — | L | P3
Comparaison des alternatives | EXPERIMENTAL | 221F1 | analytics,website | whatif.rs ; WhatIf.tsx (website#13) | bots uniquement
Lancement depuis le site | ABSENT | 00000 | — | pas de deep link | dépend de T | M | P2
Lancement depuis le jeu | ABSENT | 00000 | client | — | — | M | P2
Transformation en exercice | ABSENT | 00000 | — | — | — | L | P3
Isolation des statistiques compétitives | PARTIAL | 11100 | sim,server | commandes d'entraînement refusées hors training, absentes du replay | pas de stockage officiel (F7)
""")

DOMAINS["J"] = ("Coaching", "M", "P2", ["D"], """
Rapports post-match | TESTED | 221F1 | analytics,website | coach.rs ; docs/coach.md | 6 règles ; non calibré
Forces et faiblesses | PARTIAL | 111F1 | analytics | dna.rs, coach | percentiles vides (F8)
Erreurs récurrentes | ABSENT | 00000 | — | pas d'agrégation multi-matchs des conseils | — | M | P2
Causes des morts | ABSENT | 00000 | — | DCA planned | — | L | P2
Analyse des décisions | ABSENT | 00000 | — | — | — | XL | P3
Recommandations contextualisées | PARTIAL | 111F1 | analytics | drills.rs (table conseil → exercice) | —
Replays associés | PARTIAL | 110F1 | website | conseils de la page match | pas de lien vers l'instant
Rapports périodiques | ABSENT | 00000 | — | — | — | M | P3
Objectifs | PARTIAL | 111F1 | website | widget goal | —
Programmes d'entraînement | ABSENT | 00000 | — | — | — | L | P3
Détection des régressions | ABSENT | 00000 | — | — | — | M | P3
Assistant analytique personnel | ABSENT | 00000 | — | — | — | L | P3
Interrogation des statistiques en langage naturel | ABSENT | 00000 | — | — | — | L | P3
Génération de dashboards personnalisés | PARTIAL | 111F1 | website | 16 profils prédéfinis | pas de génération depuis les données du joueur
""")

DOMAINS["K"] = ("Academy", "M", "P2", ["A"], """
Aim Trainer web | ABSENT | 00000 | — | aucune route ; /en/academy → 404 | — | M | P2
Aim Trainer natif | PARTIAL | 111R0 | content,sim | carte aim_redline_ps, mode training, cibles (dummy) | ni exercice chronométré ni score
Flick Trainer | ABSENT | 00000 | — | — | — | M | P3
Tracking Trainer | ABSENT | 00000 | — | — | — | M | P3
Recoil Simulator | PARTIAL | 111P1 | website | RecoilPattern (/arsenal) | pas interactif | S | P2
Movement Trainer | ABSENT | 00000 | — | — | — | M | P3
Counter-strafe Trainer | ABSENT | 00000 | — | — | — | M | P3
Crosshair Generator | ABSENT | 00000 | — | cvars cl_crosshair* ; aucun générateur ni code de partage | — | S | P2
Map Explorer 2D | PARTIAL | 111P1 | website | MapPlan (/maps/{id}) | —
Map Explorer 3D | ABSENT | 00000 | — | — | — | L | P3
Scenario Generator | ABSENT | 00000 | — | — | — | L | P3
Entraînements générés depuis les erreurs | PARTIAL | 111F0 | analytics | drills.rs (exercices nommés) | aucun exercice jouable
Difficulté adaptative | ABSENT | 00000 | — | — | — | M | P3
Répétition espacée | ABSENT | 00000 | — | — | — | M | P3
Classements (Academy) | ABSENT | 00000 | — | — | — | M | P3
Records (Academy) | ABSENT | 00000 | — | — | — | S | P3
Mesure du transfert vers les matchs réels | DATA_REQUIRED | 00000 | — | F8 | — | L | P3
""")

DOMAINS["L"] = ("Project S Lab", "M", "P3", ["D", "N"], """
Comparaison des sensibilités | ABSENT | 00000 | — | — | —
Comparaison des crosshairs | ABSENT | 00000 | — | — | —
Comparaison des résolutions | ABSENT | 00000 | — | — | —
Comparaison des configurations | ABSENT | 00000 | — | — | —
Comparaison des routines | ABSENT | 00000 | — | — | —
Expériences A/B | DATA_REQUIRED | 21100 | analytics | experiment.rs (Welch, ABBA, bootstrap, bêta-binomial) ; tests sur formes closes | ni interface ni données humaines appariées
Tests croisés (ABBA) | DATA_REQUIRED | 21100 | analytics | abba_cancels_a_linear_drift | idem
Randomisation | DATA_REQUIRED | 21100 | analytics | resampling_is_seeded_and_exact_on_degenerate_cases | idem
Historique des expériences | ABSENT | 00000 | — | — | —
Mesure de progression (Lab) | ABSENT | 00000 | — | — | —
Incertitude (Lab) | DATA_REQUIRED | 21100 | analytics | intervalles bootstrap et bayésiens | idem
Comparaison avant/après | PARTIAL | 110F0 | website | widget compare | non relié à une expérience
""")

DOMAINS["M"] = ("Player DNA, Role Intelligence et Skill Tree", "M", "P3", ["D"], """
Signature comportementale | DATA_REQUIRED | 211F0 | analytics | dna.rs ; dna_axes_and_percentiles | percentiles vides (F8) ; non affichée
Styles de jeu | DATA_REQUIRED | 111F0 | analytics | dna_similarity_and_traits | idem
Profils mixtes | ABSENT | 00000 | — | — | —
Clustering | ABSENT | 00000 | — | — | —
Compatibilité entre joueurs | PARTIAL | 111F0 | analytics | similarité DNA | —
Synergie | ABSENT | 00000 | — | — | —
Détection dynamique des rôles | EXPERIMENTAL | 211F1 | analytics,website | role.rs ; roles_are_shares_of_the_team ; affiché (MatchIntelligence) | seuils non calibrés
Détection par action, round et match | PARTIAL | 111F0 | analytics | rôle par match uniquement | —
Comparaison contextualisée par rôle | ABSENT | 00000 | — | — | —
Arbre de compétences (moteur) | TESTED | 211F0 | analytics | skills.rs ; skill_tree_statuses | contenu et seuils non écrits ; non affiché
Compétences mécaniques | ABSENT | 00000 | — | — | contenu non écrit
Compétences tactiques | ABSENT | 00000 | — | — | —
Compétences collectives | ABSENT | 00000 | — | — | —
Progression réelle | DATA_REQUIRED | 00000 | — | F8 | —
Exercices associés | PARTIAL | 111F0 | analytics | drills.rs | —
Replays associés (skill tree) | ABSENT | 00000 | — | — | —
Niveaux de maîtrise | PARTIAL | 110F0 | analytics | statuts du moteur | —
Niveaux de confiance | PARTIAL | 111F0 | analytics | intervalles d'inference.rs | —
""")

DOMAINS["N"] = ("Personal Hub", "M", "P1", ["D", "G"], """
Pages multiples | TESTED | 222F1 | website | lib/hub.ts addPage ; limite 30 pages ; hub.test.ts | aucune donnée réelle (F3)
Création de pages | TESTED | 222F1 | website | addPage | —
Suppression de pages | TESTED | 222F1 | website | removePage | —
Duplication de pages | TESTED | 222F1 | website | duplicatePage | —
Réorganisation des pages | TESTED | 222F1 | website | movePage | pas de glisser-déposer des onglets
Drag and drop des widgets | TESTED | 222F1 | website | Grid.tsx onPointerDown ; moveWidget, settle | —
Redimensionnement | TESTED | 222F1 | website | resizeWidget, clampSize | —
Sections | ABSENT | 00000 | website | une grille par page | — | M | P2
Colonnes | PARTIAL | 211F1 | website | grille 12 colonnes | pas de colonnes nommées | S | P3
Onglets | PARTIAL | 211F1 | website | une page = un onglet | pas d'onglets dans une page | S | P3
Groupes | ABSENT | 00000 | website | filtres de groupe (UA §53) absents | — | M | P2
Grille responsive | TESTED | 221F1 | website | readingOrder() en mobile | —
Mode édition | TESTED | 221F1 | website | Editor.tsx | —
Mode consultation | TESTED | 221F1 | website | Hub.tsx | —
Historique (annuler / rétablir) | TESTED | 221F1 | website | record, undo, redo ; LIMIT_HISTORY 100 | —
Restauration (révisions) | TESTED | 222F1 | website | table workspace_revisions ; route hub.restore ; HubTest | —
Sauvegarde automatique | TESTED | 222F1 | website | PUT /app/hub/workspace | —
Widgets génériques | TESTED | 221F1 | website | 11 types | —
Bibliothèque de widgets | TESTED | 221F1 | website | Editor.tsx | —
Recherche de widgets | TESTED | 211F1 | website | Editor.tsx | —
Configuration des métriques | TESTED | 221F1 | website | compatible(metric, type) | —
Configuration des graphiques | PARTIAL | 211F1 | website | accents, tailles | ni axe ni échelle | S | P3
Filtres globaux | TESTED | 221F1 | website | filtres de page (période, carte, mode, résultat, N derniers) | —
Filtres locaux | TESTED | 221F1 | website | effectiveFilters | —
Comparaisons | TESTED | 221F1 | website | widget compare | —
Objectifs | TESTED | 221F1 | website | widget goal, goalProgress | —
Notes | TESTED | 221F1 | website | widget note | —
Favoris | ABSENT | 00000 | — | — | — | S | P3
Métriques personnalisées | ABSENT | 00000 | — | langage de métriques non écrit (UA §55) | — | L | P2
Explorateur statistique | PARTIAL | 111F1 | website | widgets by_field, histogram | pas d'explorateur libre (UA §54) | M | P2
Requêtes sauvegardées | PARTIAL | 110F1 | website | une requête = un widget sauvegardé | — | S | P3
Drill-down | ABSENT | 00000 | — | 0 occurrence | — | M | P2
Import | TESTED | 211F1 | website | importPages() | —
Export | TESTED | 211F1 | website | toTemplate() (configuration sans notes) | —
Partage | ABSENT | 00000 | — | pas de lien de partage | — | M | P3
Galerie communautaire | ABSENT | 00000 | — | 16 profils fixes ; pas de marketplace (UA §60) | — | L | P3
Confidentialité | TESTED | 222F1 | website | hub privé (auth) ; profil public opt-in ; démo jamais lue par les profils | —
Profil Essential | TESTED | 221F1 | website | presets.json essential | —
Profil Competitive | TESTED | 221F1 | website | presets.json competitive | —
Profil Aim Specialist | TESTED | 221F1 | website | presets.json aim | —
Profil Tactical Player | TESTED | 221F1 | website | presets.json tactical | —
Profil Entry Player | TESTED | 221F1 | website | presets.json entry | —
Profil Support Player | TESTED | 221F1 | website | presets.json support | —
Profil Sniper | TESTED | 221F1 | website | presets.json sniper | —
Profil IGL | TESTED | 221F1 | website | presets.json igl | —
Profil Coach | TESTED | 221F1 | website | presets.json coach | —
Profil Analyst | TESTED | 221F1 | website | presets.json analyst | —
Profil Improvement | TESTED | 221F1 | website | presets.json improvement | —
Profil Technical | TESTED | 221F1 | website | presets.json technical | widgets techniques sans métrique calculée (technical 0/4)
Profil Content Creator | TESTED | 221F1 | website | presets.json creator | —
Profil Minimalist | TESTED | 221F1 | website | presets.json minimalist | —
Profil Ultimate | TESTED | 221F1 | website | presets.json ultimate | —
Profil Blank Canvas | TESTED | 221F1 | website | presets.json blank | —
Profil Utility Specialist | TESTED | 22201 | website | F10 ; presets.json utility ; HubTest (17 profils) | — | S | P2
""")

DOMAINS["O"] = ("Meta Analytics", "L", "P2", ["D", "B"], """
Statistiques globales | EXPERIMENTAL | 22201 | analytics,website | F10 ; meta.json, /meta (pools officiel, hors classement, test jamais mélangés) | aucune donnée réelle (F3) | L | P2
Statistiques des armes | EXPERIMENTAL | 22201 | analytics,website | F10 ; part des kills, HS, précision, dégâts par tir, avec intervalles groupés | — | M | P2
Statistiques des maps | EXPERIMENTAL | 22201 | analytics,website | F10 ; victoires attaque, poses, post-plant par carte | — | M | P2
Statistiques des équipements | EXPERIMENTAL | 22201 | analytics,website | F10 ; confrontations d'achats, courbe d'écart d'équipement | — | M | P3
Statistiques des positions | PARTIAL | 21101 | analytics,website | F10 ; heatmap communautaire des morts affichée sur /meta | pas de zones | L | P3
Statistiques des stratégies | ABSENT | 00000 | — | — | — | XL | P3
Statistiques par rang | BLOCKED | 00000 | — | pas de rangs (domaine B) | — | M | P3
Statistiques par rôle | EXPERIMENTAL | 22201 | analytics,website | F10 ; meta.roles | — | M | P3
Statistiques par côté | EXPERIMENTAL | 22201 | analytics,website | F10 ; victoires de l'attaque par carte et global | — | S | P3
Tendances | EXPERIMENTAL | 21201 | analytics,website | F10 ; volumes par mois ; record-bots date désormais ses replays | — | M | P3
Comparaisons entre patchs | EXPERIMENTAL | 22201 | analytics,website | F10 ; meta.by_version (victoires de l'attaque, part des kills par arme) | — | M | P3
Comparaisons entre saisons | BLOCKED | 00000 | — | pas de saisons (domaine B) | — | M | P3
Classements (meta) | TESTED | 22201 | analytics,website | F10 ; meta.leaderboard (pool officielle, comptes vérifiés, ≥ 200 rounds) ; nom seulement pour un profil public (MatchesTest) | aucun compte vérifié pour l'instant | M | P3
Heatmaps communautaires | EXPERIMENTAL | 22201 | analytics,website | F10 ; death_cells affichées sur /meta | — | L | P3
Explorateur statistique avancé | EXPERIMENTAL | 22201 | analytics,website | F10 ; meta.metrics (chaque métrique ratio/médiane, globale et par carte) | — | L | P3
Dashboard d'équilibrage pour les développeurs | EXPERIMENTAL | 22201 | analytics,website | F10 ; meta.balance (intervalle qui exclut 50 %), kills par achat | — | M | P2
""")

DOMAINS["P"] = ("Smart Lineup Engine", "M", "P2", ["A"], """
Simulateur manuel | DEPLOYED | 222P1 | sim,website | calculateur /lineups (ps-lineup-wasm, worker ; .wasm servi en production, 978 343 octets) ; e2e lineups.spec.ts | .wasm de 444ec40 avec le contenu 0.5.0 (F6) | S | P1
Sélection des positions XYZ | DEPLOYED | 221P1 | website | LineupCalculator.tsx | —
Sélection depuis une map 2D | DEPLOYED | 221P1 | website | MapPlan (clic → coordonnées) | —
Sélection depuis une map 3D | ABSENT | 00000 | — | — | — | L | P3
Sélection de la cible | DEPLOYED | 222P1 | sim,website | target.rs | —
Sélection des équipements | DEPLOYED | 221P1 | website | fumigène, flash, molotov | —
Configuration de la posture | DEPLOYED | 222P1 | sim | crouched_throw testé | —
Configuration de l'orientation | DEPLOYED | 222P1 | sim | angles du lancer | —
Configuration du mouvement | ABSENT | 00000 | sim | lancers en course et sautés non pris en charge (throw.rs) | — | M | P2
Configuration du timing | PARTIAL | 111P0 | sim | lancer plein, lob, mi-force | pas de relâchement libre | S | P3
Calcul des trajectoires | DEPLOYED | 222P1 | sim | moteur natif partagé | —
Collisions (lineups) | DEPLOYED | 222P1 | sim | lob_over_the_wall_lands_behind_it | arêtes et tunneling non testés spécifiquement
Rebonds | DEPLOYED | 222P1 | sim | moteur natif | —
Friction | DEPLOYED | 222P1 | sim | moteur natif | —
Restitution | DEPLOYED | 222P1 | sim | moteur natif | —
Activation | DEPLOYED | 222P1 | sim | moteur natif | —
Zone d'effet | DEPLOYED | 211P1 | sim | fumée voxel, flash, molotov | —
Parité physique avec le moteur natif | TESTED | 222P1 | sim | tests/fidelity.rs ; .wasm identique au natif sous Node (37 981 simulations) | lancers à l'arrêt seulement ; .wasm de production ≠ simulation v0.5.0 (F6) | S | P1
Recherche automatique | DEPLOYED | 222P1 | sim | search.rs (10 tests) | heuristique, sans optimum garanti
Recherche depuis une position fixe | DEPLOYED | 222P1 | sim | fixed_position_search | —
Recherche depuis une zone | DEPLOYED | 222P1 | sim | anchored_only_zone_search_uses_landmarks | ps_citadel : 0 solution ancrée (audit du 04/12)
Recherche inverse | ABSENT | 00000 | — | — | — | M | P3
Recherche depuis un replay | ABSENT | 00000 | — | — | — | M | P3
Recherche multicritère | PARTIAL | 211P1 | sim | score.rs | pondérations non justifiées par des données | S | P3
Recherche avec repères obligatoires | DEPLOYED | 221P1 | sim | anchored_only | —
Raffinement | TESTED | 221P1 | sim | search.rs | —
Optimisation | TESTED | 221P1 | sim | lineup_bench : 150 512 simulations en 0,26 s (20 threads, 04/12) | —
Validation native | TESTED | 222R1 | sim | fidelity.rs | —
Comparaison des solutions | PARTIAL | 111P1 | website | liste triée | — | S | P3
Progression de recherche | TESTED | 221P1 | sim,website | progression du worker | —
Annulation | TESTED | 221P1 | sim,website | annulation | —
Cache | ABSENT | 00000 | — | — | — | S | P3
Budgets de calcul | TESTED | 222P1 | sim | budget_is_respected_single_thread | —
""")

DOMAINS["Q"] = ("Smart Landmark Engine", "L", "P3", ["P"], """
Position Anchor Engine | TESTED | 221P1 | sim | ps-lineup anchors.rs ; finds_the_concave_corner_and_wall_ends | reproductibilité humaine non mesurée
Crosshair Anchor Engine | PARTIAL | 211P1 | sim | crosshair_anchors_are_visible_convex_corners | FOV, résolution et qualité ignorés
Détection des coins de murs | TESTED | 221P1 | sim | idem | —
Intersections | PARTIAL | 111P0 | sim | coins concaves et convexes | —
Bordures | PARTIAL | 111P0 | sim | bouts de murs | —
Renfoncements | PARTIAL | 111P0 | sim | coins concaves | —
Piliers | ABSENT | 00000 | — | — | —
Caisses | ABSENT | 00000 | — | props inconnus de la simulation | —
Changements de textures | ABSENT | 00000 | — | textures inconnues de la simulation | —
Transitions de matériaux | ABSENT | 00000 | — | — | —
Décals statiques | ABSENT | 00000 | — | — | —
Repères architecturaux | PARTIAL | 111P0 | sim | géométrie des brushes | —
Positions de blocage naturelles | PARTIAL | 111P0 | sim | coins | —
Validation de l'accessibilité | TESTED | 221P1 | sim | teleport_is_refused_where_the_player_does_not_fit | —
Détection de repères visibles | PARTIAL | 211P1 | sim | visibilité géométrique | —
Analyse du contraste | ABSENT | 00000 | — | nécessite le rendu | —
Analyse de l'unicité | ABSENT | 00000 | — | — | —
Analyse de la stabilité | ABSENT | 00000 | — | — | —
Compatibilité multi-FOV | ABSENT | 00000 | — | — | —
Compatibilité multi-résolution | ABSENT | 00000 | — | — | —
Compatibilité multi-qualité graphique | ABSENT | 00000 | — | — | —
Recherche conjointe position/visée | PARTIAL | 211P1 | sim | anchored_only_zone_search_uses_landmarks | ps_citadel : 0 solution ancrée
Instructions automatiques | PARTIAL | 111P1 | sim,website | export setpos/setang | pas d'instructions rédigées
Classement selon la facilité de reproduction | PARTIAL | 111P1 | sim | score.rs (simplicité) | non calibré
""")

DOMAINS["R"] = ("Robustness Engine", "M", "P3", ["P"], """
Simulation Monte Carlo | TESTED | 222P1 | sim | robust.rs ; robustness_counts_ledge_falls_as_failures_and_walls_as_invalid (sim#15) | —
Variations de position | TESTED | 221P1 | sim | ErrorModel | hypothèses non mesurées
Variations de visée | TESTED | 221P1 | sim | ErrorModel | idem
Variations de timing | PARTIAL | 111P0 | sim | — | —
Variations de mouvement | ABSENT | 00000 | — | lancers en mouvement non pris en charge | —
Analyse de sensibilité | CODE_ONLY | 20000 | sim | robust::tolerance_map | aucun test (audit du 04/12, anomalie 9) | S | P2
Taux de réussite | TESTED | 222P1 | sim | Wilson (wilson_matches_reference_values) | —
Incertitude | TESTED | 222P1 | sim | intervalles de Wilson | —
Tolérance aux erreurs | DATA_REQUIRED | 211P0 | sim | ErrorModel documenté | aucune mesure humaine (F8)
Difficulté | ABSENT | 00000 | — | 0 occurrence dans ps-lineup et le site | —
Mémorisation | ABSENT | 00000 | — | — | —
Lineup Quality Score | PARTIAL | 211P1 | sim | score.rs | non calibré
Classement multicritère | PARTIAL | 211P1 | sim | score.rs | —
Validation humaine | DATA_REQUIRED | 00000 | — | F8 | —
Calibration (robustesse) | DATA_REQUIRED | 00000 | — | F8 | —
""")

DOMAINS["S"] = ("Vidéos automatiques des stuffs", "L", "P3", ["P", "H"], """
Véritable map texturée | ABSENT | 00000 | — | 0 occurrence ffmpeg / MediaRecorder / mp4 ; viewer 3D schématique | le client sait capturer (capture.rs, autotest) : base possible
Véritables matériaux | ABSENT | 00000 | — | — | —
Véritables équipements | ABSENT | 00000 | — | — | —
Vue première personne (vidéo) | ABSENT | 00000 | — | — | —
Position exacte du joueur | ABSENT | 00000 | — | — | —
Orientation exacte | ABSENT | 00000 | — | — | —
Crosshair (vidéo) | ABSENT | 00000 | — | — | —
Repère de placement | ABSENT | 00000 | — | — | —
Repère de visée | ABSENT | 00000 | — | — | —
Instructions (vidéo) | ABSENT | 00000 | — | — | —
Lancer | ABSENT | 00000 | — | — | —
Trajectoire (vidéo) | ABSENT | 00000 | — | — | —
Collisions (vidéo) | ABSENT | 00000 | — | — | —
Rebonds (vidéo) | ABSENT | 00000 | — | — | —
Résultat final | ABSENT | 00000 | — | — | —
Aperçu interactif | PARTIAL | 110P0 | website | trajectoire sur le plan 2D du calculateur | —
Vidéo explicative | ABSENT | 00000 | — | — | —
Vidéo courte | ABSENT | 00000 | — | — | —
Captures | PARTIAL | 211P1 | client,website | capture.rs + autotest ; captures CI par release | scènes, pas lineups ; bloquées (F4)
Miniatures | PARTIAL | 111P1 | content | miniatures de cartes | pas de lineups
Encodage | ABSENT | 00000 | — | — | —
Stockage (vidéos) | ABSENT | 00000 | — | — | —
Lecture depuis le site | ABSENT | 00000 | — | CSP media-src 'self' prête, aucun média | —
Validation de la fidélité physique (vidéo) | ABSENT | 00000 | — | — | —
""")

DOMAINS["T"] = ("Console et intégration native", "S", "P2", ["A", "B"], """
setpos | DEPLOYED | 222R1 | sim,server,client | ps-sim training.rs ; server training.rs (server#13) ; console du client (client#38) ; client alpha.10, serveur v0.3.0 | inutilisable sur le serveur officiel (F1) ; mode training uniquement
getpos | DEPLOYED | 222R1 | sim,server,client | TrainingCmd::GetPos | idem
getpos_exact | ABSENT | 00000 | — | 0 occurrence | getpos imprime déjà un bloc de commandes | S | P3
setang | DEPLOYED | 222R1 | sim,server,client | TrainingCmd::SetAng | idem
getang | ABSENT | 00000 | — | 0 occurrence | inclus dans getpos | S | P3
lookat | CODE_ONLY | 10100 | sim | ps-lineup anchors.rs (angles vers un point) | pas de commande console | S | P3
getlookat | ABSENT | 00000 | — | — | — | S | P3
getstate | ABSENT | 00000 | — | — | — | S | P3
setstance | DEPLOYED | 222R1 | sim,server,client | TrainingCmd::SetStance | idem
setvelocity | ABSENT | 00000 | — | — | — | S | P3
give | ABSENT | 00000 | — | — | — | S | P2
reset_round | ABSENT | 00000 | — | méthode interne des bots seulement (bots/team.rs) | — | S | P2
reset_position | ABSENT | 00000 | — | — | — | S | P3
lineup_load | ABSENT | 00000 | — | — | — | M | P2
lineup_preview | ABSENT | 00000 | — | — | — | M | P3
lineup_test | ABSENT | 00000 | — | — | — | M | P3
lineup_reset | ABSENT | 00000 | — | — | — | S | P3
lineup_capture | ABSENT | 00000 | — | — | — | M | P3
Copie des commandes (site) | DEPLOYED | 221P1 | website | export setpos/setang du calculateur | —
Import des coordonnées | PARTIAL | 111R1 | client | collage d'un bloc getpos dans la console | —
Chargement d'un stuff par identifiant | ABSENT | 00000 | — | ids par contenu (export.rs) sans commande | — | M | P2
Deep links | ABSENT | 00000 | — | aucun schéma d'URL enregistré | — | M | P2
Lancement des sessions d'entraînement | PARTIAL | 111R1 | client | partie locale en mode Entraînement (ui.rs) | pas depuis le site
Restauration des positions et orientations | DEPLOYED | 222R1 | sim | lineup reproduit au bit près (tests) | —
Compatibilité des versions | PARTIAL | 121R1 | server,docs | GAME_PROTOCOL + empreinte des données | protocole 2 publié, serveur officiel en 1 (F1) ; COMPATIBILITY_MATRIX.md arrêtée à 2026.11-alpha.1 | S | P0
Restrictions côté serveur | TESTED | 222R1 | server | refus hors training, slot de la connexion, débit borné (docs/training-commands.md) | —
Blocage des commandes privilégiées en compétition | TESTED | 222R1 | server,sim | refus hors training ; aucun client hôte sur un dédié (listen_host=false) | —
""")

DOMAINS["U"] = ("Lineup Knowledge Base et Lineup Mastery", "M", "P3", ["P", "B"], """
Bibliothèque personnelle | ABSENT | 00000 | — | aucun stockage par compte | — | M | P2
Bibliothèque d'équipe | BLOCKED | 00000 | — | pas d'équipes (domaine V) | —
Bibliothèque communautaire | ABSENT | 00000 | — | — | —
Brouillons | ABSENT | 00000 | — | — | —
Favoris (lineups) | ABSENT | 00000 | — | — | —
Collections (lineups) | ABSENT | 00000 | — | — | —
Publication volontaire | ABSENT | 00000 | — | — | —
Partage (lineups) | PARTIAL | 110P0 | website | URL /lineups/{map} | pas de lien vers un lineup précis
Tags | ABSENT | 00000 | — | — | —
Recherche (lineups) | ABSENT | 00000 | — | — | —
Filtres (lineups) | ABSENT | 00000 | — | — | —
Vidéos (lineups) | ABSENT | 00000 | — | voir domaine S | —
Commandes (lineups) | DEPLOYED | 221P1 | website | voir domaine T | —
Détection des doublons | CODE_ONLY | 21100 | sim | id par contenu (export.rs) | —
Variantes | ABSENT | 00000 | — | — | —
Validation communautaire | ABSENT | 00000 | — | — | —
Signalement | ABSENT | 00000 | — | — | —
Versionnement (lineups) | CODE_ONLY | 21100 | sim | hash de contenu (export.rs) | —
Revalidation après patch | CODE_ONLY | 21100 | sim | export::revalidate | aucun job
Régénération des vidéos | ABSENT | 00000 | — | — | —
Proposition de remplacement | ABSENT | 00000 | — | — | —
Prégénération de stuffs pour les nouvelles maps | ABSENT | 00000 | — | — | —
Exercices d'apprentissage | ABSENT | 00000 | — | — | —
Suivi des tentatives | ABSENT | 00000 | — | — | —
Taux de réussite (joueur) | ABSENT | 00000 | — | — | —
Erreurs de placement | ABSENT | 00000 | — | — | —
Erreurs de visée | ABSENT | 00000 | — | — | —
Progression (lineups) | ABSENT | 00000 | — | — | —
Maîtrise (lineups) | ABSENT | 00000 | — | — | —
Intégration au Skill Tree | ABSENT | 00000 | — | — | —
""")

DOMAINS["V"] = ("Teams, Scouting et Esport", "L", "P3", ["B"], """
Création d'équipes | ABSENT | 00000 | — | 0 occurrence ; /en/teams → 404 | —
Gestion des membres | ABSENT | 00000 | — | — | —
Rôles (équipe) | ABSENT | 00000 | — | — | —
Permissions (équipe) | ABSENT | 00000 | — | — | —
Roster | ABSENT | 00000 | — | — | —
Statistiques collectives | ABSENT | 00000 | — | — | —
Comparaisons (équipes) | ABSENT | 00000 | — | — | —
Synergie (équipe) | ABSENT | 00000 | — | — | —
Scouting | ABSENT | 00000 | — | — | —
Recrutement | ABSENT | 00000 | — | — | —
Scrim Tracker | ABSENT | 00000 | — | — | —
Playbooks | ABSENT | 00000 | — | — | —
Map Planner | ABSENT | 00000 | — | — | —
Bibliothèque d'utilitaires | ABSENT | 00000 | — | — | —
Stuffs d'équipe | ABSENT | 00000 | — | — | —
Annotations collectives | ABSENT | 00000 | — | — | —
Analyse collective des replays | ABSENT | 00000 | — | — | —
Coach Dashboard | PARTIAL | 111F1 | website | profil « Coach » du hub (personnel) | pas multi-joueurs
Tournament Hub | ABSENT | 00000 | — | — | —
Tournois | ABSENT | 00000 | — | — | —
Brackets | ABSENT | 00000 | — | — | —
Calendrier | ABSENT | 00000 | — | — | —
Classements (esport) | ABSENT | 00000 | — | — | —
Esport Database | ABSENT | 00000 | — | — | —
Profils compétitifs | ABSENT | 00000 | — | — | —
Challenges communautaires | ABSENT | 00000 | — | — | —
Outils de création de contenu | ABSENT | 00000 | — | profil « Content Creator » du hub seulement | —
""")

DOMAINS["W"] = ("Game Intel et recherche globale", "M", "P2", ["C"], """
Encyclopédie des armes | DEPLOYED | 222P1 | website,content | /arsenal depuis game-data.json | contenu 0.5.0 (F4)
Encyclopédie des équipements | PARTIAL | 111P1 | website | grenades sur /arsenal | armure et kit non décrits | S | P3
Encyclopédie des maps | DEPLOYED | 212P1 | website | /maps/{id} | de_kovna absente (F4)
Caractéristiques officielles | DEPLOYED | 222P1 | website | valeurs lues du contenu (GameContent.php) ; GameTextsTest | —
Patterns de recoil | DEPLOYED | 222P1 | website | RecoilPattern | —
Callouts | PARTIAL | 111P1 | website | libellés de carte sur MapPlan | pas de liste de callouts | S | P3
Documentation des mécaniques | PARTIAL | 111P1 | website,sim | /gameplay ; docs/ de la simulation (GitHub) | — | S | P3
Documentation des statistiques | PARTIAL | 111P1 | website,analytics | /stats ; docs/metrics.md (GitHub) | — | S | P2
Glossaire | ABSENT | 00000 | website | glossaire développeur dans Project-s-docs seulement | — | S | P3
Comparaison des versions | ABSENT | 00000 | — | — | —
Recherche globale | ABSENT | 00000 | — | /en/search → 404 ; aucun composant | — | M | P2
Autocomplétion | ABSENT | 00000 | — | — | —
Tolérance aux fautes | ABSENT | 00000 | — | — | —
Alias | ABSENT | 00000 | — | — | —
Synonymes | ABSENT | 00000 | — | — | —
Recherche multilingue | ABSENT | 00000 | — | — | —
Actions rapides | ABSENT | 00000 | — | — | —
""")

DOMAINS["X"] = ("Developer Platform", "L", "P3", ["B"], """
API publique | ABSENT | 00000 | — | /api, /api/v1, /openapi.json → 404 ; seule route de données : /matches/{id}/data/{file} | F7 | XL
Versionnement de l'API | ABSENT | 00000 | — | — | —
Documentation OpenAPI | ABSENT | 00000 | — | 0 spécification OpenAPI | —
Authentification (API) | ABSENT | 00000 | — | — | —
Clés API | ABSENT | 00000 | — | — | —
Scopes | ABSENT | 00000 | — | — | —
Quotas | ABSENT | 00000 | — | — | —
Rate limiting | PARTIAL | 211P1 | website | throttle:20,1 (Steam), throttle:120,1 (hub) | pas d'API à limiter
SDK Rust | ABSENT | 00000 | — | — | —
SDK TypeScript | ABSENT | 00000 | — | — | —
SDK Python | ABSENT | 00000 | — | — | —
Environnement de test (API) | ABSENT | 00000 | — | — | —
Exemples | ABSENT | 00000 | — | — | —
Accès aux données autorisées | ABSENT | 00000 | — | — | —
""")

DOMAINS["Y"] = ("Environnement créatif", "M", "P3", [], """
Blender | INTEGRATED | 221R1 | studio,content | Project-s-studio config/manifest.toml (Blender 5.2.5) ; pipeline GLB de Project-s-content tools/asset-pipeline | Windows uniquement ; aucune CI ne l'exécute
Meshy | ABSENT | 00000 | studio | 0 occurrence | — | S
Tripo | PARTIAL | 21101 | studio | TripoSG (open source, image → 3D) ; 47,7 s, 5,8 Go de VRAM (docs/bilan.md) | TripoSG ≠ service Tripo ; forme sans texture
Microsoft TRELLIS2 | ABSENT | 00000 | studio | 0 occurrence | — | S
ArtCraft | ABSENT | 00000 | studio | 0 occurrence | — | S
MCP nécessaires | INTEGRATED | 21101 | studio | mcp-for-blender épinglé (config/sources.json) ; passerelle MCP (orchestrator/src/gateway.rs) | —
Skill Claude | INTEGRATED | 21101 | studio | skills/process-create, skills/process-stop | —
Commande /process-create | PARTIAL | 21101 | studio | skills/process-create/SKILL.md | essayée seulement jusqu'à la demande d'autorisation (docs/bilan.md)
Commande /process-stop | PARTIAL | 21101 | studio | skills/process-stop/SKILL.md | idem
Supervision des services | INTEGRATED | 22101 | studio | orchestrateur Rust (cf.exe) ; arrêt mesuré en 0,4 à 0,9 s | —
Interface web | INTEGRATED | 22101 | studio | dashboard Vite ; e2e ui.mjs | —
Gestion des rendus | INTEGRATED | 21101 | studio | workers de rendu | —
Génération de modèles | PARTIAL | 21101 | studio | modèle simple 3,6 s ; caisse avec LOD 18,6 s | —
Génération de textures | PARTIAL | 21101 | studio | TextureCraft 15,7 s ; SDXL | —
Création des maps | PARTIAL | 21101 | studio | mapkit/ ; carte « Halle » | aucun playtest humain
Validation des assets | PARTIAL | 211R1 | studio,content | contrôles automatiques ; ps-content-check | « caisse-ia-nettoyee » passe les contrôles avec un débris visible
Validation des collisions | PARTIAL | 111R1 | studio,content | métadonnées de collision du pipeline GLB | —
Export vers le moteur | INTEGRATED | 221R1 | content | GLB → Project-s-content → client | —
""")

DOMAINS["Z"] = ("Architecture et qualité technique", "M", "P1", [], """
Organisation multi-dépôts | DEPLOYED | 222P1 | docs | 15 dépôts ; ADR 0007 ; REPOSITORY_MAP.md ; tools/check_boundaries.py | dépôt hérité Projet-S-old ; ≈30 branches distantes obsolètes | S | P3
Contrats versionnés | PARTIAL | 211R1 | protocol,docs | ps-types, ps-replay, ps-core-protocol taggés v0.1.1 | COMPATIBILITY_MATRIX.md non mise à jour pour GAME_PROTOCOL 2 ; versions croisées (F6) | S | P0
Mutualisation (une physique, un format, un moteur de stats) | TESTED | 222P1 | sim,analytics,website | ps-lineup réutilise ps-sim ; .wasm = moteur natif ; analytics = re-simulation | doublons restants : DUPLICATION_REPORT.md
Instrumentation native | PARTIAL | 211R1 | analytics,sim | tout est déduit par re-simulation (collect.rs voit tout le Sim) | aucune télémétrie client (FPS, réseau, matériel) | M | P2
Traitements asynchrones | ABSENT | 00000 | website | matches:sync chaque minute (cron Laravel) ; aucune file de jobs | — | M | P1
Workers analytiques | ABSENT | 00000 | — | ps-analyze est une CLI lancée à la main (F3) | — | M | P0
Workers de rendu | ABSENT | 00000 | — | — | — | L | P3
Stockage des replays | PARTIAL | 110R1 | server | fichiers locaux --replays, jamais collectés | — | M | P0
Stockage des assets | DEPLOYED | 222R1 | content | dépôt Git + releases | —
Cache | DEPLOYED | 221P1 | website | PublicPageCache ; Cache::remember (match.json) | —
Préagrégations | ABSENT | 00000 | website | agrégation à la requête (MetricAggregator) | — | M | P2
Reprocessing (pipeline) | ABSENT | 00000 | — | voir domaine E | — | M | P2
Migrations | DEPLOYED | 221P1 | website | 5 migrations Laravel (SQLite) | Core PostgreSQL prévu, inexistant
Sécurité | PARTIAL | 211R1 | server,netcode,website | UDP chiffré, CSP, Steam OpenID, revue des commandes d'entraînement ; crash distant corrigé (server#11) | serveur non authentifié (MITM) ; replays non signés ; serveur officiel obsolète (F1) | M | P1
Permissions | PARTIAL | 111P1 | website,server | auth Laravel ; jeton admin du serveur | aucun rôle d'administration | M | P2
Confidentialité | TESTED | 221P1 | website | stats privées par défaut, profil public opt-in (décision du 04/12) | aucune politique de confidentialité publiée | S | P1
Tests unitaires | TESTED | 222P1 | all | #[test] : simulation 129, client 82, analytics 59, content 26, engine 20, protocol 19, server 10, netcode 8, studio 8, lab 7 ; site : 12 classes PHPUnit, 4 fichiers vitest | —
Tests d'intégration | TESTED | 221P1 | sim,analytics | replay, fidelity, golden | goldens dépendants du contenu local (audit du 04/12)
Tests E2E | TESTED | 221P1 | website,client | Playwright (lineups, matches, site) en CI ; autotest du client | aucun E2E client ↔ serveur officiel | M | P1
Tests mathématiques | TESTED | 221P1 | analytics,sim | vecteurs partagés inference.json ; wilson_matches_reference_values ; welch_by_hand | —
Tests physiques | TESTED | 222P1 | sim | fidelity.rs | —
Benchmarks | TESTED | 211P1 | sim,lab,analytics | criterion ; lineup_bench ; Project-s-lab results/bench ; ps-analyze costs (coût par famille, docs/costs.md) | —
Optimisation CI/CD | DEPLOYED | 222P1 | docs | rust.yml v0.2.0 commun (docs/ci-performance.md) | Release Please en échec sur main pour infra et lab | S | P3
Sauvegardes | PARTIAL | 101R0 | infra | docs/postgresql-backup.md | PostgreSQL inexistant ; SQLite du site sans sauvegarde documentée | S | P1
Rollback | PARTIAL | 101R0 | infra | docs/rollback.md | jamais exercé | S | P2
Documentation | PARTIAL | 211P1 | all | SCOPE, AGENTS, docs/ par dépôt | dérives : status.md (cartes « primitives »), replay-format.md (chemins game-sim), COMPATIBILITY_MATRIX.md | S | P2
""")

# Spec section → (domain, status, note). Requirements of a section inherit this
# status (granularity "section"). A section missing here is a method instruction.
SPEC_SECTIONS = {
    "MP": {
        "0": ("Z", "NOT_APPLICABLE", "mission"), "1": ("Z", "NOT_APPLICABLE", "consigne d'audit"),
        "2": ("C", "NOT_APPLICABLE", "benchmark (analytics docs/competitive-benchmark.md)"),
        "3": ("C", "NOT_APPLICABLE", "benchmark"), "4": ("C", "NOT_APPLICABLE", "vision"),
        "5": ("C", "DEPLOYED", "domaine C"), "6": ("C", "PARTIAL", "SEO présent mais désactivé (F5) ; pas d'analytics du site"),
        "7": ("D", "PARTIAL", "instrumentation par re-simulation ; pas de télémétrie réseau ni de performance"),
        "8": ("Z", "PARTIAL", "collecte = replay d'entrées ; pas de niveaux de télémétrie"),
        "9": ("H", "TESTED", "format .psrp"), "10": ("H", "FRONTEND_READY", "replay 2D sans données (F3)"),
        "11": ("H", "PARTIAL", "3D schématique, sans textures ni vue FPS"),
        "12": ("H", "PARTIAL", "highlights calculés ; ni partage ni export vidéo"),
        "13": ("D", "PARTIAL", "93/170 métriques calculées"), "14": ("F", "EXPERIMENTAL", "S-Rating 0.1 non calibré"),
        "15": ("G", "PARTIAL", "ni heatmaps ni matrice des duels"), "16": ("J", "PARTIAL", "coach 0.1, 6 règles"),
        "17": ("O", "ABSENT", "aucune page meta"), "18": ("K", "PARTIAL", "Nade Solver = calculateur /lineups ; le reste est absent"),
        "19": ("W", "ABSENT", "aucune recherche"), "20": ("B", "ABSENT", "F7"), "21": ("V", "ABSENT", "aucune équipe"),
        "22": ("V", "ABSENT", "aucun outil esport"), "23": ("W", "PARTIAL", "arsenal et cartes seulement"),
        "24": ("Z", "PARTIAL", "CLI ps-analyze sans pipeline (F3)"), "25": ("X", "ABSENT", "aucune API"),
        "26": ("Z", "PARTIAL", "intégrité : autorité serveur ; confidentialité : opt-in"),
        "27": ("C", "PARTIAL", "game-content bloqué (F4)"), "28": ("C", "PARTIAL", "pas de mesure Lighthouse publiée"),
        "29": ("Z", "TESTED", "tests"), "30": ("Z", "DEPLOYED", "CI v0.2.0"), "31": ("Z", "PARTIAL", "documentation avec dérives"),
        "32": ("Z", "NOT_APPLICABLE", "ordre de réalisation"),
        "33": ("Z", "PARTIAL", "parcours joueur complet impossible (F1, F3)"),
        "34": ("Z", "NOT_APPLICABLE", "consignes"), "35": ("Z", "NOT_APPLICABLE", "rapport"), "36": ("Z", "NOT_APPLICABLE", "vision"),
    },
    "UA": {
        "0": ("Z", "NOT_APPLICABLE", "mission"), "1": ("Z", "NOT_APPLICABLE", "audit"),
        "2": ("Z", "TESTED", "source unique : registre + re-simulation"),
        "3": ("E", "TESTED", "Metric Registry"), "4": ("E", "TESTED", "classes A–E dans registry.rs"),
        "5": ("D", "PARTIAL", "re-simulation ; pas de télémétrie client"), "6": ("E", "TESTED", "tick 128 Hz commun"),
        "7": ("E", "PARTIAL", "détection d'interactions partielle"), "8": ("E", "ABSENT", "normalisation"),
        "9": ("E", "TESTED", "incertitude"), "10": ("D", "TESTED", "statistiques générales"),
        "11": ("E", "PARTIAL", "visibilité LOS seulement"), "12": ("D", "PARTIAL", "flick et tracking absents"),
        "13": ("D", "EXPERIMENTAL", "crosshair placement"), "14": ("D", "PARTIAL", "recoil"), "15": ("D", "TESTED", "movement"),
        "16": ("E", "ABSENT", "positioning"), "17": ("F", "ABSENT", "TIS"), "18": ("E", "EXPERIMENTAL", "duels"),
        "19": ("F", "ABSENT", "xD"), "20": ("D", "PARTIAL", "fenêtre fixe"), "21": ("D", "ABSENT", "space"),
        "22": ("D", "TESTED", "flash ; fumée absente"), "23": ("D", "TESTED", "économie"), "24": ("F", "ABSENT", "xR"),
        "25": ("F", "ABSENT", "WPA"), "26": ("F", "ABSENT", "xC"), "27": ("E", "ABSENT", "information state"),
        "28": ("D", "ABSENT", "awareness"), "29": ("E", "ABSENT", "decision"),
        "30": ("E", "EXPERIMENTAL", "branchement + « Et si ? » sur bots"),
        "31": ("F", "ABSENT", "DCA"), "32": ("E", "ABSENT", "adaptability"), "33": ("E", "ABSENT", "teamplay"),
        "34": ("E", "ABSENT", "learning"), "35": ("E", "ABSENT", "technical"), "36": ("F", "PARTIAL", "S-Rating seul"),
        "37": ("E", "ABSENT", "farming"), "38": ("E", "ABSENT", "model registry"), "39": ("E", "DATA_REQUIRED", "F8"),
        "40": ("E", "DATA_REQUIRED", "F8"), "41": ("E", "ABSENT", "cold start"), "42": ("E", "ABSENT", "dérives"),
        "43": ("E", "TESTED", "tests statistiques (experiment.rs, inference.rs)"),
        "44": ("N", "FRONTEND_READY", "hub déployé sans données (F3)"), "45": ("G", "FRONTEND_READY", "public / privé"),
        "46": ("N", "TESTED", "pages"), "47": ("N", "TESTED", "builder"), "48": ("E", "TESTED", "Widget Registry"),
        "49": ("N", "PARTIAL", "11 types ; ni widgets replay ni lineup"), "50": ("N", "PARTIAL", "configuration partielle"),
        "51": ("N", "PARTIAL", "16 profils sur 17"), "52": ("N", "ABSENT", "pas de configuration initiale intelligente"),
        "53": ("N", "PARTIAL", "pas de filtres de groupe"), "54": ("N", "PARTIAL", "explorateur partiel"),
        "55": ("N", "ABSENT", "métriques personnalisées"), "56": ("N", "ABSENT", "drill-down"),
        "57": ("H", "ABSENT", "aucun widget replay"), "58": ("N", "TESTED", "objectifs"),
        "59": ("N", "PARTIAL", "import / export sans lien de partage"),
        "60": ("N", "ABSENT", "marketplace"), "61": ("N", "PARTIAL", "information progressive partielle"),
        "62": ("C", "PARTIAL", "design propre, pas calqué sur CStonx"), "63": ("W", "ABSENT", "recherche"),
        "64": ("J", "ABSENT", "assistant"), "65": ("N", "TESTED", "workspaces + revisions"), "66": ("E", "TESTED", "query planner"),
        "67": ("N", "PARTIAL", "aucune mesure de performance publiée"), "68": ("N", "TESTED", "auth, limites, aucun code utilisateur exécuté"),
        "69": ("Z", "PARTIAL", "pipeline manuel"), "70": ("E", "TESTED", "feature store (features.json, F10)"), "71": ("Z", "PARTIAL", "pas de re-simulation de l'historique (features.json) ; méta reconstruite depuis les match.json"),
        "72": ("E", "PARTIAL", "lignage sans retraitement"), "73": ("D", "TESTED", "312 métriques déclarées, 283 calculées (F10)"),
        "74": ("N", "PARTIAL", "Utility Specialist fait (F10) ; partage absent"), "75": ("Z", "PARTIAL", "voir DUPLICATION_REPORT.md"),
        "76": ("Z", "NOT_APPLICABLE", "ordre"), "77": ("Z", "PARTIAL", "documentation"), "78": ("Z", "NOT_APPLICABLE", "rapport"),
        "79": ("Z", "NOT_APPLICABLE", "consigne"),
    },
    "VU": {
        "1": ("A", "NOT_APPLICABLE", "mission"), "2": ("Z", "NOT_APPLICABLE", "consigne d'économie"), "3": ("Z", "NOT_APPLICABLE", "consigne"),
        "4": ("A", "DEPLOYED", "assets Kenney / Quaternius intégrés"), "5": ("A", "DEPLOYED", "ASSET_SOURCES, licences"),
        "6": ("Y", "INTEGRATED", "pipeline GLB"), "7": ("A", "DEPLOYED", "bibliothèque Project-s-content"),
        "8": ("A", "PARTIAL", "DA stylisée"), "9": ("A", "DEPLOYED", "animations ; foot sliding non mesuré"),
        "10": ("A", "DEPLOYED", "aim_redline_ps"), "11": ("A", "DEPLOYED", "de_foundry ; défauts mesurés par le studio"),
        "12": ("Y", "PARTIAL", "pipeline de cartes"), "13": ("A", "DEPLOYED", "NavGraph"), "14": ("A", "DEPLOYED", "rendu"),
        "15": ("A", "PARTIAL", "optimisation sans mesure avant/après complète"), "16": ("A", "DEPLOYED", "serveur sans assets graphiques"),
        "17": ("A", "DEPLOYED", "sélection des cartes"), "18": ("C", "PARTIAL", "captures CI bloquées (F4)"),
        "19": ("Z", "TESTED", "validation technique"), "20": ("A", "DEPLOYED", "releases"), "21": ("Z", "NOT_APPLICABLE", "priorités"),
    },
}

# Spec n° 2 (Advanced Intelligence, Replay & Smart Lineup Engine), matrix of
# docs/audit/: sections whose status changed since the 4/12 audit.
SPEC2_UPDATES = {
    "2": ("EXPERIMENTAL", "« Et si ? » fusionné et déployé (website#13, analytics#6), sans données en production (F3)"),
    "6": ("EXPERIMENTAL", "whatif fusionné (analytics#6, website#13)"),
    "23": ("TESTED", "qualité branchée dans analyze et affichée (analytics#6, website#13)"),
    "53": ("DEPLOYED", "setpos/setang/setstance/getpos dans le client alpha.10 et le serveur v0.3.0 ; inutilisables sur le serveur officiel (F1)"),
}
# Old vocabulary of docs/audit → statuses of this registry.
SPEC2_STATUS_MAP = {
    "TESTED": "TESTED", "EXPERIMENTAL": "EXPERIMENTAL", "IMPLEMENTED": "CODE_ONLY", "PARTIAL": "PARTIAL",
    "DATA_REQUIRED": "DATA_REQUIRED", "BLOCKED": "BLOCKED", "MISSING": "ABSENT", "VALIDATED": "PRODUCTION_VALIDATED",
    "METHOD": "NOT_APPLICABLE",
}
