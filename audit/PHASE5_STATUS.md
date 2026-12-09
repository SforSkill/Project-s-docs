# Phase 5 : état des tâches C, N, V, W, X et X-P0-02, X-P1-02, X-P1-04, X-P1-08 (9/12/2026)

Domaines C (site public), N (hub personnel), V (équipes, esport, communauté), W (Game Intel, recherche) et X (plateforme développeurs). Source : `IMPLEMENTATION_BACKLOG.json`. Ce fichier ne modifie pas le registre généré : il donne l’état après la phase 5. Journal : [`docs/phase5/JOURNAL.md`](../docs/phase5/JOURNAL.md).

PR et branches : Project-s-website#20 (brouillon, `feat/phase5-portal`), Project-s-simulation `feat/phase5-damage-op`, Project-s-server `feat/phase5-heartbeat`, Project-S `fix/phase5-autotest-shots`. **Rien n’est fusionné** : la fusion de main du site déploie la production et attend l’accord du propriétaire.

Statuts : `IMPLEMENTED` = code, tests et doc dans une PR (reste la fusion et la vérification en production) ; `PARTIAL` = une partie livrée ; `BLOCKED` = dépend d’une autre tâche ; `NOT_DONE` = non fait. Tout ce qui reste est dans `TODO.md` sur la branche `to-do`.

| Statut | Tâches |
|---|---|
| BLOCKED | 1 |
| IMPLEMENTED | 126 |
| NOT_DONE | 8 |
| PARTIAL | 5 |

Total : 140 tâches, dont 51 déjà livrées avant la phase 5 et inchangées (« existant »).

| Tâche | Registre | P | Titre | Statut | Preuve | Reste |
|---|---|---|---|---|---|---|
| X-P0-02 | — | P0 | Réparer la capture « redline-vue-fps » du workflow Game content et republier le contenu du site | PARTIAL | Project-S `fix/phase5-autotest-shots` : captures comptées depuis l’entrée en jeu, attente de l’écriture avant de quitter (`shots_from: in_game`) ; capture.py compatible ≤ alpha.10 | release client puis workflow Game content vert ; régénération du contenu en 0.6.1 |
| X-P1-02 | — | P1 | Décider de l'indexation du site (SITE_INDEXABLE) | IMPLEMENTED | Project-s-website#20 : `php artisan site:indexing [--check]` rend tout le site avec l’indexation active et vérifie pages publiques, pages privées noindex, robots.txt ; SITE_INDEXABLE reste à false | décision du propriétaire (ne pas basculer sans elle) |
| X-P1-04 | — | P2 | Supprimer la copie TypeScript de damage.rs (ballistics.ts) au profit du .wasm | IMPLEMENTED | Project-s-simulation `feat/phase5-damage-op` : `Op::Damage` dans ps-sim-wasm ; ballistics.ts supprimé côté site (3 divergences corrigées) | fusion ; .wasm du site reconstruit |
| X-P1-08 | — | P2 | Profil « Utility Specialist » du hub et widget lineups | IMPLEMENTED | Project-s-website#20 : profil « utility » dans presets.json (17 profils, HubTest) et widget `utility_specialist` | — |
| BL-046 | C-002 | P3 | Navigation cohérente | IMPLEMENTED | Project-s-website#20 : méga-menu groupé (`nav.ts`, NAV_GROUPS), menu mobile groupé, pied de page sur les mêmes groupes ; e2e | — |
| BL-047 | C-004 | P2 | Vidéos du véritable jeu | NOT_DONE | aucune vidéo de jeu servie | captures vidéo du vrai client (dépend de X-P0-02) |
| BL-048 | C-005 | P3 | Arsenal | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-049 | C-006 | P1 | Maps | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-050 | C-008 | P3 | Roadmap | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-051 | C-009 | P3 | Devlogs | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-052 | C-010 | P3 | Changelog | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-053 | C-011 | P0 | Téléchargement | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-054 | C-012 | P2 | Launcher | NOT_DONE | docs/planned/launcher.md seulement | launcher (dépôt client) |
| BL-055 | C-013 | P2 | Mises à jour automatiques du jeu | NOT_DONE | — | vérificateur de mise à jour du client |
| BL-056 | C-014 | P2 | Statut des serveurs | IMPLEMENTED | Project-s-website#20 : /status et /status.json (heartbeats ServerHeartbeat, états online/offline/stale/maintenance, cache 30 s) ; Project-s-server `feat/phase5-heartbeat` : route /heartbeat ; StatusTest | fusion serveur ; configurer SITE_STATUS_SERVERS en production |
| BL-057 | C-015 | P3 | Nombre de joueurs | IMPLEMENTED | Project-s-website#20 : joueurs humains des heartbeats ; `null` (jamais 0 inventé) si aucun serveur ne répond | idem BL-056 |
| BL-058 | C-016 | P2 | Onboarding | NOT_DONE | pas de parcours d’accueil ni de FAQ | onboarding, FAQ, configuration recommandée |
| BL-059 | C-018 | P3 | Thèmes (clair/sombre) | IMPLEMENTED | Project-s-website#20 (779f630) : bascule clair/sombre dans les deux en-têtes | — |
| BL-060 | C-019 | P3 | Responsive | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-061 | C-020 | P1 | SEO technique (meta, canonical, hreflang) | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-062 | C-021 | P2 | Sitemap | IMPLEMENTED | Project-s-website#20 : sitemap avec Intel, galerie et défis seulement s’ils ont du contenu | — |
| BL-063 | C-022 | P1 | Robots.txt | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-064 | C-023 | P3 | Données structurées | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-065 | C-024 | P3 | Open Graph | IMPLEMENTED | Project-s-website#20 : mécanisme d’activation vérifié (site:indexing --check) ; noindex des équipes à petit échantillon, tournois brouillons/privés, listes vides, modèles | activation = décision du propriétaire |
| BL-066 | C-025 | P1 | Pages indexables | IMPLEMENTED | mécanisme livré ; voir X-P1-02 | décision du propriétaire |
| BL-067 | C-026 | P2 | Partage des performances | IMPLEMENTED | Project-s-website#20 : galerie de modèles du hub (configuration seulement), cartes de partage | — |
| BL-068 | C-027 | P2 | Analytics respectueux de la vie privée | IMPLEMENTED | Project-s-website#20 : `/a` sans cookie ni IP stockée, respect DNT/GPC, robots ignorés, agrégats par jour, purge 400 j ; page /privacy ; AnalyticsTest | — |
| BL-069 | C-028 | P3 | Suivi des conversions | PARTIAL | Project-s-website#20 : événements download_click, release_click, sign_in, team_created, share_published ; `analytics:report` | tableau de bord des conversions |
| BL-070 | C-029 | P3 | Intégrations communautaires | NOT_DONE | /community : GitHub uniquement | Discord ou forum (décision et comptes du propriétaire) |
| BL-071 | C-030 | P0 | Automatisation des contenus (release → site) | BLOCKED | dépend de X-P0-02 | régénération du contenu 0.6.1 après la release client |
| BL-287 | N-001 | P1 | Pages multiples | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-288 | N-002 | P1 | Création de pages | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-289 | N-003 | P1 | Suppression de pages | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-290 | N-004 | P1 | Duplication de pages | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-291 | N-005 | P1 | Réorganisation des pages | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-292 | N-006 | P1 | Drag and drop des widgets | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-293 | N-007 | P1 | Redimensionnement | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-294 | N-008 | P2 | Sections | IMPLEMENTED | Project-s-website#20 (064bcae) : widget `section` repliable (aucune requête quand replié) | — |
| BL-295 | N-009 | P3 | Colonnes | IMPLEMENTED | Project-s-website#20 : colonnes configurables (registre v2) | — |
| BL-296 | N-010 | P3 | Onglets | IMPLEMENTED | Project-s-website#20 : conteneur `tabs` | — |
| BL-297 | N-011 | P2 | Groupes | IMPLEMENTED | Project-s-website#20 : conteneur `group` | — |
| BL-298 | N-012 | P1 | Grille responsive | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-299 | N-013 | P1 | Mode édition | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-300 | N-014 | P1 | Mode consultation | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-301 | N-015 | P1 | Historique (annuler / rétablir) | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-302 | N-016 | P1 | Restauration (révisions) | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-303 | N-017 | P1 | Sauvegarde automatique | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-304 | N-018 | P1 | Widgets génériques | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-305 | N-019 | P1 | Bibliothèque de widgets | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-306 | N-020 | P1 | Recherche de widgets | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-307 | N-021 | P1 | Configuration des métriques | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-308 | N-022 | P3 | Configuration des graphiques | IMPLEMENTED | Project-s-website#20 : 15 visualisations, affichages, réglages viz/field2 dans l’éditeur | — |
| BL-309 | N-023 | P1 | Filtres globaux | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-310 | N-024 | P1 | Filtres locaux | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-311 | N-025 | P1 | Comparaisons | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-312 | N-026 | P1 | Objectifs | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-313 | N-027 | P1 | Notes | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-314 | N-028 | P3 | Favoris | IMPLEMENTED | Project-s-website#20 : pages favorites, dossiers, widget `favorites` | — |
| BL-315 | N-029 | P2 | Métriques personnalisées | IMPLEMENTED | Project-s-website#20 : métriques personnelles en langage fermé (App\Hub\Expression : pas de SQL ni de JS) ; ExpressionTest | — |
| BL-316 | N-030 | P2 | Explorateur statistique | IMPLEMENTED | Project-s-website#20 (73edcff) : /app/explorer privé, expression vérifiée, export | — |
| BL-317 | N-031 | P3 | Requêtes sauvegardées | IMPLEMENTED | Project-s-website#20 : requêtes enregistrées dans le document du hub, widget `query` | — |
| BL-318 | N-032 | P2 | Drill-down | NOT_DONE | — | drill-down d’un widget vers les matchs |
| BL-319 | N-033 | P1 | Import | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-320 | N-034 | P1 | Export | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-321 | N-035 | P3 | Partage | IMPLEMENTED | Project-s-website#20 : partage d’une page du hub (paramètres de la page) ; configuration seulement, CommunityTest | — |
| BL-322 | N-036 | P3 | Galerie communautaire | IMPLEMENTED | Project-s-website#20 : /gallery, versions, favoris, une utilisation par compte, signalement (masquage à 3), modération admin ; CommunityTest | — |
| BL-323 | N-037 | P1 | Confidentialité | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-324 | N-038 | P1 | Profil Essential | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-325 | N-039 | P1 | Profil Competitive | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-326 | N-040 | P1 | Profil Aim Specialist | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-327 | N-041 | P1 | Profil Tactical Player | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-328 | N-042 | P1 | Profil Entry Player | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-329 | N-043 | P1 | Profil Support Player | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-330 | N-044 | P1 | Profil Sniper | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-331 | N-045 | P1 | Profil IGL | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-332 | N-046 | P1 | Profil Coach | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-333 | N-047 | P1 | Profil Analyst | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-334 | N-048 | P1 | Profil Improvement | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-335 | N-049 | P1 | Profil Technical | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-336 | N-050 | P1 | Profil Content Creator | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-337 | N-051 | P1 | Profil Minimalist | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-338 | N-052 | P1 | Profil Ultimate | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-339 | N-053 | P1 | Profil Blank Canvas | IMPLEMENTED | existant ; inchangé en phase 5 | validation en production |
| BL-340 | N-054 | P2 | Profil Utility Specialist | IMPLEMENTED | Project-s-website#20 : profil utility + widget utility_specialist (X-P1-08) | — |
| BL-493 | V-001 | P3 | Création d'équipes | IMPLEMENTED | Project-s-website#20 (683930b) : création, visibilité publique/privée (404 aux tiers) | premières équipes réelles |
| BL-494 | V-002 | P3 | Gestion des membres | IMPLEMENTED | Project-s-website#20 (683930b) : invitations, retrait, transfert | premières équipes réelles |
| BL-495 | V-003 | P3 | Rôles (équipe) | IMPLEMENTED | Project-s-website#20 (683930b) : rôles (App\Teams\TeamRole) | premières équipes réelles |
| BL-496 | V-004 | P3 | Permissions (équipe) | IMPLEMENTED | Project-s-website#20 (683930b) : matrice de permissions côté serveur (TeamAccess) ; TeamsTest | premières équipes réelles |
| BL-497 | V-005 | P3 | Roster | IMPLEMENTED | Project-s-website#20 (683930b) : roster et postes | premières équipes réelles |
| BL-498 | V-006 | P3 | Statistiques collectives | IMPLEMENTED | Project-s-website#20 (683930b) : TeamStats sur matchs analysés, taille d’échantillon | premières équipes réelles |
| BL-499 | V-007 | P3 | Comparaisons (équipes) | IMPLEMENTED | Project-s-website#20 (683930b) : comparaison de deux équipes | premières équipes réelles |
| BL-500 | V-008 | P3 | Synergie (équipe) | IMPLEMENTED | Project-s-website#20 (683930b) : synergie par paire, descriptive (pas une garantie) | premières équipes réelles |
| BL-501 | V-009 | P3 | Scouting | IMPLEMENTED | Project-s-website#20 (683930b) : scouting (profils publics seulement) | premières équipes réelles |
| BL-502 | V-010 | P3 | Recrutement | IMPLEMENTED | Project-s-website#20 (683930b) : annonces de recrutement et candidatures | premières équipes réelles |
| BL-503 | V-011 | P3 | Scrim Tracker | IMPLEMENTED | Project-s-website#20 (683930b) : Scrim Tracker | premières équipes réelles |
| BL-504 | V-012 | P3 | Playbooks | IMPLEMENTED | Project-s-website#20 (683930b) : playbooks versionnés (PlaybookSchema) | premières équipes réelles |
| BL-505 | V-013 | P3 | Map Planner | IMPLEMENTED | Project-s-website#20 (683930b) : Map Planner sur les plans générés | premières équipes réelles |
| BL-506 | V-014 | P3 | Bibliothèque d'utilitaires | IMPLEMENTED | Project-s-website#20 (683930b) : utilitaires des playbooks pris dans la bibliothèque de lineups | premières équipes réelles |
| BL-507 | V-015 | P3 | Stuffs d'équipe | IMPLEMENTED | Project-s-website#20 (683930b) : stuffs partagés de l’équipe (lineups des playbooks) | premières équipes réelles |
| BL-508 | V-016 | P3 | Annotations collectives | IMPLEMENTED | Project-s-website#20 (683930b) : marques et notes d’équipe/staff | premières équipes réelles |
| BL-509 | V-017 | P3 | Analyse collective des replays | PARTIAL | Project-s-website#20 : statistiques collectives des matchs analysés | revue de replay à plusieurs (annotations synchronisées) |
| BL-510 | V-018 | P3 | Coach Dashboard | PARTIAL | Project-s-website#20 : tableau de bord coach de l’équipe (multi-joueurs) | suivi coach dans le temps |
| BL-511 | V-019 | P3 | Tournament Hub | IMPLEMENTED | Project-s-website#20 (683930b) : Esport : hub des tournois | premières équipes réelles |
| BL-512 | V-020 | P3 | Tournois | IMPLEMENTED | Project-s-website#20 (683930b) : tournois : inscription, report/confirmation, litiges | premières équipes réelles |
| BL-513 | V-021 | P3 | Brackets | IMPLEMENTED | Project-s-website#20 (683930b) : Bracket simple, double élimination, toutes rondes ; BracketTest | premières équipes réelles |
| BL-514 | V-022 | P3 | Calendrier | IMPLEMENTED | Project-s-website#20 (683930b) : calendrier des tournois | premières équipes réelles |
| BL-515 | V-023 | P3 | Classements (esport) | PARTIAL | Project-s-website#20 : classements par tournoi | classement global (pas de compétitions générées) |
| BL-516 | V-024 | P3 | Esport Database | IMPLEMENTED | Project-s-website#20 (683930b) : base esport : tournois publics, résultats vérifiés | premières équipes réelles |
| BL-517 | V-025 | P3 | Profils compétitifs | IMPLEMENTED | Project-s-website#20 (683930b) : profils compétitifs (équipes et résultats) | premières équipes réelles |
| BL-518 | V-026 | P3 | Challenges communautaires | IMPLEMENTED | Project-s-website#20 : /challenges, proposition → modération, mesure sur matchs finis analysés, classement des profils publics ; challenges:refresh horaire ; CommunityTest | — |
| BL-519 | V-027 | P3 | Outils de création de contenu | NOT_DONE | profil « Content Creator » du hub seulement | outils de création de contenu |
| BL-520 | W-001 | P3 | Encyclopédie des armes | IMPLEMENTED | Project-s-website#20 (00e165c) : Game Intel — armes, généré depuis les configs | — |
| BL-521 | W-002 | P3 | Encyclopédie des équipements | IMPLEMENTED | Project-s-website#20 (00e165c) : Game Intel — équipements et grenades, généré depuis les configs | — |
| BL-522 | W-003 | P3 | Encyclopédie des maps | IMPLEMENTED | Project-s-website#20 (00e165c) : Game Intel — maps, généré depuis les configs | — |
| BL-523 | W-006 | P3 | Callouts | IMPLEMENTED | Project-s-website#20 (00e165c) : Game Intel — callouts, généré depuis les configs | — |
| BL-524 | W-007 | P3 | Documentation des mécaniques | IMPLEMENTED | Project-s-website#20 (00e165c) : Game Intel — mécaniques, généré depuis les configs | — |
| BL-525 | W-008 | P2 | Documentation des statistiques | IMPLEMENTED | Project-s-website#20 (00e165c) : Game Intel — statistiques (Metric Registry), généré depuis les configs | — |
| BL-526 | W-009 | P3 | Glossaire | IMPLEMENTED | Project-s-website#20 (00e165c) : Game Intel — glossaire, généré depuis les configs | — |
| BL-527 | W-010 | P2 | Comparaison des versions | IMPLEMENTED | Project-s-website#20 (00e165c) : Game Intel — comparaison des versions (tags de release), généré depuis les configs | — |
| BL-528 | W-011 | P2 | Recherche globale | IMPLEMENTED | Project-s-website#20 (779f630) : recherche globale (Ctrl+K) ; SearchTest (rien de privé) | — |
| BL-529 | W-012 | P2 | Autocomplétion | IMPLEMENTED | Project-s-website#20 (779f630) : autocomplétion et suggestions OpenSearch ; SearchTest (rien de privé) | — |
| BL-530 | W-013 | P2 | Tolérance aux fautes | IMPLEMENTED | Project-s-website#20 (779f630) : tolérance aux fautes (OSA) ; SearchTest (rien de privé) | — |
| BL-531 | W-014 | P2 | Alias | IMPLEMENTED | Project-s-website#20 (779f630) : alias ; SearchTest (rien de privé) | — |
| BL-532 | W-015 | P2 | Synonymes | IMPLEMENTED | Project-s-website#20 (779f630) : synonymes ; SearchTest (rien de privé) | — |
| BL-533 | W-016 | P2 | Recherche multilingue | IMPLEMENTED | Project-s-website#20 (779f630) : deux langues ; SearchTest (rien de privé) | — |
| BL-534 | W-017 | P2 | Actions rapides | IMPLEMENTED | Project-s-website#20 (779f630) : actions rapides ; SearchTest (rien de privé) | — |
| BL-535 | X-001 | P3 | API publique | IMPLEMENTED | Project-s-website#20 (ded9602) : API v1 (/api/v1) ; DeveloperPlatformTest | — |
| BL-536 | X-002 | P3 | Versionnement de l'API | IMPLEMENTED | Project-s-website#20 (ded9602) : versionnement /v1 ; DeveloperPlatformTest | — |
| BL-537 | X-003 | P3 | Documentation OpenAPI | IMPLEMENTED | Project-s-website#20 (ded9602) : OpenAPI 3.1 (parité routes testée) ; DeveloperPlatformTest | — |
| BL-538 | X-004 | P3 | Authentification (API) | IMPLEMENTED | Project-s-website#20 (ded9602) : Bearer ; DeveloperPlatformTest | — |
| BL-539 | X-005 | P3 | Clés API | IMPLEMENTED | Project-s-website#20 (ded9602) : clés (hash SHA-256, affichées une fois, 5 max) ; DeveloperPlatformTest | — |
| BL-540 | X-006 | P3 | Scopes | IMPLEMENTED | Project-s-website#20 (ded9602) : scopes public:read, profile:read, teams:read ; DeveloperPlatformTest | — |
| BL-541 | X-007 | P3 | Quotas | IMPLEMENTED | Project-s-website#20 (ded9602) : quotas journaliers (429 + X-RateLimit-*) ; DeveloperPlatformTest | — |
| BL-542 | X-008 | P3 | Rate limiting | IMPLEMENTED | Project-s-website#20 (ded9602) : throttle par IP et quota par clé ; DeveloperPlatformTest | — |
| BL-543 | X-009 | P3 | SDK Rust | NOT_DONE | générateur tools/sdk : TypeScript et Python seulement | SDK Rust |
| BL-544 | X-010 | P3 | SDK TypeScript | IMPLEMENTED | Project-s-website#20 (ded9602) : SDK TypeScript généré ; DeveloperPlatformTest | — |
| BL-545 | X-011 | P3 | SDK Python | IMPLEMENTED | Project-s-website#20 (ded9602) : SDK Python généré ; DeveloperPlatformTest | — |
| BL-546 | X-012 | P3 | Environnement de test (API) | IMPLEMENTED | Project-s-website#20 (ded9602) : clés de test (sandbox, données d’exemple marquées) ; DeveloperPlatformTest | — |
| BL-547 | X-013 | P3 | Exemples | IMPLEMENTED | Project-s-website#20 (ded9602) : exemples /developers ; DeveloperPlatformTest | — |
| BL-548 | X-014 | P3 | Accès aux données autorisées | IMPLEMENTED | Project-s-website#20 (ded9602) : accès limité aux données publiques et aux siennes ; DeveloperPlatformTest | — |
