# Phase 1/5 : jeu, Core, matchmaking et infrastructure (journal)

Journal de reprise du chantier « Phase 1 » (domaines A, B, Y, Z et tâches
X-P0-01, X-P0-05, X-P1-03, X-P1-05, X-P1-06, X-P2-01 du
[backlog](../../audit/IMPLEMENTATION_BACKLOG.json)). Il permet de reprendre
après une coupure : lire d'abord **État courant**, puis vérifier contre
`git status` / `git log` / les PR ouvertes de chaque dépôt.

Règles : un statut « fait » cite une preuve (PR, commit, sortie de test). Le
travail restant va aussi dans `TODO.md` de la branche `to-do`.

## Périmètre (baseline 07/12/2026)

93 tâches : 6 P0, 21 P1, 20 P2, 46 P3 (A : 20, B : 25, Y : 18, Z : 24, X : 6).
Liste reproductible :

```sh
python -c "import json;d=json.load(open('audit/IMPLEMENTATION_BACKLOG.json',encoding='utf-8'))['tasks'];X={'X-P0-01','X-P0-05','X-P1-03','X-P1-05','X-P1-06','X-P2-01'};[print(t['id'],t.get('registry_id',''),t['priority'],t['title']) for t in d if (t.get('domain') or '')[:1] in 'ABYZ' and t.get('domain') or t['id'] in X]"
```

## Décisions du propriétaire (07/12/2026)

- Créer le dépôt **privé** `SforSkill/Project-s-core` (prévu par
  [docs/planned/core.md](../planned/core.md)).
- L'orchestrateur est un **crate du workspace Core** (`ps-orchestrator`),
  derrière un trait de fournisseur ; il sortira dans son dépôt quand la charge
  le justifiera. Écart assumé avec [docs/planned/orchestrator.md](../planned/orchestrator.md).
- Publication : branches poussées et PR ouvertes, **sans fusion, sans release,
  sans déploiement** par l'agent.

## Versions vérifiées le 07/12/2026 (GitHub releases)

| Composant | Dernière release | Note |
|---|---|---|
| Client Project-S | v0.1.0-alpha.10 (06/12) | PR #40 (ticket signé) ouverte |
| Serveur | v0.3.0 (06/12) | PR release 0.4.0 ouverte (#16) |
| Simulation | v0.5.0 (04/12) | PR release 0.6.0 ouverte (#17) |
| Contenu | v0.6.1 (04/12) | |
| Protocole | v0.1.1 (04/12) | `ps-core-protocol` : tickets, événements, résultats |
| Netcode | v0.1.1 | |
| Moteur | v0.2.0 | |

Le serveur officiel de production n'est pas vérifiable d'ici (pas d'accès au
VPS) : X-P0-01 reste une action du propriétaire.

## Environnement de l'agent

- Windows, Rust 1.100 (toolchain des dépôts), MSVC présent.
- Pas de Docker ni de PostgreSQL en local. Le Core stocke son état dans un
  journal JSONL à écrivain unique (ADR 0001 de Project-s-core) ; PostgreSQL
  est reporté (TODO).
- `cargo-deny` n'est pas installé en local : les alertes de dépendances ne se
  voient qu'en CI.

## État courant

(mis à jour à chaque étape, le plus récent en haut)

- 07/12, soir : **lien serveur ↔ Core de bout en bout**.
  - Project-s-server#17 :
    - un compte n'a qu'une connexion, et seul le ticket le plus récent est honoré ;
    - fil `core_link` : heartbeat, allocation, présence, résultat ;
    - match officiel limité à l'effectif, camps imposés ;
    - 18 tests ; clippy propre avec toutes les features et sans les features par défaut ; CI verte.
  - Project-s-protocol#5 : `HeartbeatReply`, `Allocation`, `PresenceReport`. La CI était rouge à cause de RUSTSEC-2026-0649 et 0650 (serde_json) ; corrigé en 8f0e79e (serde_json 1.0.157).
  - Project-s-core : CI rouge sur `boundaries` (ps-core-protocol et ps-types non listés), corrigée en 49d7f4d. Release Please échoue avec « appId option is required » : le secret de l'App n'est pas ouvert au dépôt privé. **Action du propriétaire.**
  - `tools/smoke_core_server.py` : SMOKE OK avec le Core cfdaf0a (49d7f4d ne change que boundaries.toml), le serveur #17 et le contenu v0.6.1 (heartbeat compatible, client obsolète refusé, 10 joueurs, allocation reçue, ticket, métriques).
  - COMPATIBILITY_MATRIX.md (release 2026.12-alpha.1, smoke test, mise à jour et retour arrière), API_CONTRACTS.md, `releases/2026.12-alpha.1.toml` (brouillon).
  - Registre : domaine B mis à jour (fait F11 ; statut `API_READY` au plus, rien n'est déployé). `build_registry.py` écrit en LF et garde les identifiants `BL-*` stables : une tâche résolue reste avec `state = "closed"`, et un identifiant n'est jamais réattribué.
- 07/12, après-midi : **Project-s-core** créé en privé (main cfdaf0a puis 49d7f4d) :
  - comptes, code d'appareil, sessions et refresh tokens à rotation ;
  - file, groupes, sélection des matchs, équilibrage, classement Weng–Lin (comparé à Elo et Glicko : `docs/rating.md`) ;
  - saisons, sanctions hiérarchisées, journal d'audit, tickets Ed25519 ;
  - crate `ps-orchestrator` (placement idempotent, compatibilité des versions) ;
  - tests : 22 d'acceptation, 4 HTTP, 1 comparatif de classement.
  - Revue de sécurité faite. Les constats corrigeables sont corrigés ; les autres sont listés dans `SECURITY.md` (« Limites connues ») et dans le TODO.
- 07/12 : journal créé ; démarrage du Core.

### Reste à faire (aussi dans TODO.md, branche `to-do`)

- Domaine A (jeu et moteur), domaine Y (environnement créatif), reste du domaine Z, benchmarks à 128 Hz.
- X-P0-05 (avertissement sur /download du site), X-P1-05, X-P1-06, X-P2-01. X-P2-01 archive un dépôt : c'est une action destructive, à confirmer par le propriétaire.
- Le client parle au Core : code d'appareil, file, ticket (après Project-S#40).
- Fusion et releases (propriétaire) : protocol#5 → v0.2.0, simulation (tag de `ClientMsg::Authenticate`), server#17 → v0.4.0, puis la release globale 2026.12-alpha.1.
