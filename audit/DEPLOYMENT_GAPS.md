# Écarts de déploiement (07/12/2026)

Ce que la production sert réellement, comparé au code et aux artefacts publiés.
Preuves brutes : [evidence/production-site-probe.txt](evidence/production-site-probe.txt),
[evidence/official-game-server.txt](evidence/official-game-server.txt),
[evidence/ci-main-2026-12-07.txt](evidence/ci-main-2026-12-07.txt).

## Ce qui tourne

| Composant | En production | Dernière version publiée | Écart |
|---|---|---|---|
| Serveur de jeu officiel (VPS, `project-s-server@duel1`) | **0.2.0-alpha.1** (28/11), contenu v0.2.0, protocole 1, démarré le 28/11 | serveur **v0.3.0** (06/12), contenu v0.6.1, protocole 2 | 5 releases de retard ; **refuse le client publié** (F1) |
| Client distribué (GitHub Releases, lien du site) | v0.1.0-alpha.10 (06/12) | idem | aucun |
| Image Docker du serveur (ghcr.io) | v0.3.0 publiée par le workflow Docker | idem | pas déployée sur le VPS |
| Site (Laravel, VPS) | commit **ccb1ea9** = tête de `main` (job deploy vert du 04/12) | idem | aucun pour le code |
| Contenu de jeu affiché par le site | **0.5.0** | 0.6.1 | workflow « Game content » en échec pour alpha.9 et alpha.10 (F4) |
| Calculateur de lineups (.wasm du site) | simulation **444ec40** (non taggé), contenu 0.5.0 | simulation v0.5.0, contenu 0.6.1 | état de la physique non publié (F6) |
| Analyse des matchs (ps-analyze) | **aucun déploiement** : CLI lancée à la main | pas de release (aucun tag sur Project-s-analytics) | aucun match en production (F3) |
| Base du site | SQLite (volume de stockage) | — | aucune sauvegarde documentée |
| Core, matchmaking, orchestrateur | inexistants | — | F7 |
| Staging | **aucun environnement accessible** | Project-s-infra décrit 4 environnements Compose | non déployés |

`main` correspond bien à la production pour le site. Il **ne correspond pas** pour le
jeu en ligne : `main` du serveur est en v0.3.0, la production en 0.2.0-alpha.1.

## Routes du site : code ↔ production

Toutes les routes de `routes/web.php` ont été appelées (voir la preuve brute).

| Route | Production | Remarque |
|---|---|---|
| `/{locale}` et 12 pages publiques | 200 | sitemap : 52 URL |
| `/{locale}/maps/de_kovna` | **404** | carte publiée dans le contenu v0.6.1, absente du site (F4) |
| `/{locale}/stats` | 200 | `matches: []`, `example: null` |
| `/{locale}/matches` | 301 → `/stats` | aucune page de match atteignable : aucun match |
| `/{locale}/app` | 200 (connexion Steam) | espace authentifié : **non exploré par l'auditeur** (aucun compte de test) |
| `/{locale}/app/hub` | 302 → `/app` (non connecté) | |
| `/{locale}/app/stats` | 404 | ne correspond à aucune route (`/app/{section}` attend une section connue) ; lien mort potentiel |
| `/{locale}/player` | 301 → `/app` | ancienne route encore liée dans le HTML de l'en-tête |
| `/auth/steam` | 302 vers Steam OpenID | fonctionne |
| `/api`, `/api/v1`, `/openapi.json` | 404 | aucune API publique |
| `/academy`, `/meta`, `/teams`, `/search` | 404 | domaines K, O, V, W absents |

### Pages existantes mais non référencées, ou vides

- **Vides en production** (codées, testées en CI, sans données réelles) : `/stats`
  (liste des matchs), `/matches/{id}`, `/app` (espace joueur), `/app/hub`,
  `/app/matches/{id}`, `/players/{steamId}`. Le **mode démo** (`POST /app/demo`)
  remplit l'espace avec 24 matchs de bots : c'est la seule façon de voir ces pages
  remplies. C'est une démonstration documentée (DemoData.php), **pas** une fausse
  implémentation : elle n'écrit rien et n'est jamais lue par les profils publics.
- **Non référencées dans la navigation** : `/matches/{id}` (seulement depuis `/stats`),
  `/players/{steamId}` (lien depuis l'espace joueur quand le profil est public).
- **Réservées** : `/app/*` (connexion Steam), `/app/dev-link` (refusée hors
  `PLAYER_DEV_LINKS`, jamais en production).
- **Obsolètes** : `/player` (redirection).

### Données fictives

Aucune donnée fictive servie comme réelle n'a été trouvée. Les seules données non
issues de vrais joueurs sont la fixture de test (`tests/fixtures/matches`) et le mode
démo explicite. Le site dit lui-même que « les serveurs n'enregistrent pas encore le
Steam ID » (`lang/*/player.php`) : c'est exact.

## Backend ↔ frontend

| Fonction backend | Front | Production |
|---|---|---|
| Catalogue de métriques (analytics) | hub, pages de match | catalogue présent, **aucune valeur réelle** |
| `whatif.json`, rôles, qualité, exercices (analytics#6) | « Et si ? », Intelligence (website#13) | aucun match |
| Player DNA, Skill Tree, expériences A/B (analytics#5) | **aucun affichage** | — |
| Lignage (analytics) | non exploité | — |
| Commandes d'entraînement (serveur v0.3.0) | export setpos/setang du calculateur | inutilisables sur le serveur officiel |
| `ps-core-protocol` | aucun | — |

## Ce qui empêche de dire « déployé = utilisable »

1. F1 : serveur officiel incompatible avec le client publié. **Tâche X-P0-01**
   (action sur la production, par le propriétaire).
2. F4 : contenu du site bloqué par une capture vide. **X-P0-02**.
3. F3 : aucune identité dans les replays, aucune collecte. **X-P0-03, X-P0-04**.
4. F5 : site non indexable (décision à confirmer). **X-P1-02**.
5. Release Please en échec sur `main` de Project-s-infra et Project-s-lab (sans effet
   sur la production, mais aucune version publiée de ces dépôts).
