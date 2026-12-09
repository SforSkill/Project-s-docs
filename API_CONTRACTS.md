# Contrats de communication

Chaque contrat a :
- un seul propriétaire, la crate qui le définit ;
- une constante de version ;
- des tests de sérialisation dans le dépôt propriétaire.

Les composants ne partagent jamais de structures internes : ils échangent uniquement ces types.

| Communication | Transport | Contrat | Version | État |
|---|---|---|---|---|
| Client ↔ Server (jeu) | UDP chiffré, 4 canaux | `ps-transport` (poignée de main, chiffrement, fiabilité) + `ps-sim-net::proto` (messages de jeu, snapshots delta, flux urgent) | `TRANSPORT_VERSION = 1`, `GAME_PROTOCOL = 2` (passage en revue : Project-s-simulation#13) | **implémenté** |
| Contenu partagé client/serveur | fichiers | `Project-s-content/manifests/content.toml` (format 1, sha256 par fichier, `data_fingerprint`) | `format = 1`, contenu `0.1.0` | **implémenté** |
| Replays | fichier `.psrp` | `ps-replay` (conteneur), `ps-sim-net::record` (contenu) | `FORMAT_VERSION = 1` | **implémenté** (enregistrement, relecture en test ; aucun lecteur dans le client) |
| Exploitation du serveur | HTTP local (127.0.0.1), jeton Bearer | `/health`, `/metrics` (Prometheus), `/status`, `/command` ([deployment.md](https://github.com/SforSkill/Project-s-server/blob/main/docs/deployment.md)) | non versionné (outil local) | **implémenté** |
| Client → Core | HTTPS | authentification (code d'appareil, Steam via le site), sessions, file, groupes, tickets : API de Project-s-core (`docs/api.md`, privé), types `ps-core-protocol::{matchmaking, error}` | `PROTOCOL_VERSION = 1.0` (`ps-types`) ; compatibilité par `[compat]` du Core | **service implémenté** (Project-s-core, sans tag) ; client prévu |
| Notifications client | WebSocket | `ps-core-protocol::events::EventEnvelope` | `ENVELOPE_VERSION = 1` | contrat défini, **service prévu** |
| Core → Server | ticket signé, porté par le client (`ClientMsg::Authenticate`) | `ps-core-protocol::ticket::TicketClaims` (Ed25519, `PS-TICKET-V1\0`) | `TICKET_VERSION = 1` | **implémenté** : émis par le Core ; vérifié par le serveur (signature, serveur, match, équipe, expiration ; un seul ticket, le plus récent, par compte) |
| Server → Core | HTTP sur réseau privé, fil dédié hors du tick, secret par serveur | `ps-core-protocol::{heartbeat, results}` : `ServerHeartbeat` → `HeartbeatReply { incompatible, allocation }`, `PresenceReport`, `MatchResult` | `HEARTBEAT_INTERVAL_MS = 5000`, timeout 20 000 | **implémenté** (Project-s-protocol#5, Project-s-server#17, non fusionnées) |
| Core → Orchestrator | appel interne (crate `ps-orchestrator` du Core) | `Orchestrator::place` (idempotent sur `match_id`) | — | **implémenté** dans Project-s-core |
| Orchestrator → Node | canal authentifié | à définir | — | **prévu** |
| Server → Anti-cheat | événements + preuves en stockage objet | `ANTICHEAT_EVIDENCE_CREATED` (`object_key`, détecteur, version, confiance) | `ENVELOPE_VERSION = 1` | contrat défini, **prévu** |
| Admin → Core | HTTPS, rôles `moderator`/`admin` | `/v1/admin/*` : serveurs, rôles, sanctions, journal d'audit (Project-s-core `docs/api.md`) | — | **implémenté** (Project-s-core) |

Détail des contrats du back-end : [contracts.md](https://github.com/SforSkill/Project-s-protocol/blob/main/docs/contracts.md). Détail du transport : [network.md](https://github.com/SforSkill/Project-s-netcode/blob/main/docs/network.md). Format des replays : [replay-format.md](https://github.com/SforSkill/Project-s-protocol/blob/main/docs/replay-format.md).

## Poignée de main client ↔ serveur

```mermaid
sequenceDiagram
  participant C as Client (ps-netclient)
  participant S as Serveur (ps-server)
  C->>S: HELLO (TRANSPORT_VERSION)
  S-->>C: CHALLENGE (cookie sans état)
  C->>S: CONNECT (cookie, clé éphémère)
  S-->>C: ACCEPT — canal chiffré
  C->>S: Join { name, protocol = GAME_PROTOCOL, data_fingerprint, version, reconnect }
  alt protocole ou contenu différent
    S-->>C: Kicked(« version incompatible … »), puis fermeture
  else compatible
    S-->>C: Welcome + snapshot complet
    loop 128 Hz
      C->>S: UserCmd horodatés en sous-tick
      S-->>C: snapshots delta + flux urgent
    end
  end
```

## Commandes d'entraînement (`GAME_PROTOCOL = 2`)

- `ClientMsg::Training(String)` (variante ajoutée en dernier) : une ligne `setpos`, `setang`, `setstance` ou `getpos`, au plus `TRAINING_LINE_MAX = 256` octets. Elle ne porte aucun slot : le serveur l'applique au joueur de la connexion.
- `ServerMsg::Placement(Teleport)` (ajoutée en dernier) : placement normalisé après une commande acceptée ; le client recale sa prédiction et sa vue dessus. `getpos` et les refus répondent par un `Notice`.
- Accepté seulement en mode `training`, avec un débit borné par connexion. Règles côté serveur : `Project-s-server/docs/training-commands.md` ; côté simulation : `Project-s-simulation/docs/lineup-engine.md`.

## Ticket de connexion (mode officiel)

1. Le Core vérifie le compte (Trust : pas de bannissement actif), réserve le joueur sur un match, puis émet `TicketClaims { version, ticket_id, account_id, session_id, match_id, server_id, team, ranked, game_protocol, issued_at, expires_at }`, valable quelques dizaines de secondes, enveloppé dans `SignedTicket { claims, key_id, signature }`.
2. Il signe `SIGNING_CONTEXT || JSON(claims)` avec sa clé privée Ed25519. **La clé privée ne quitte jamais le Core.**
3. Le client transmet le ticket au serveur après `Join`, dans `ClientMsg::Authenticate`. Ce message est facultatif (le mode communautaire s'en passe) et existe depuis `GAME_PROTOCOL = 2` : le format sur le fil ne change pas.
4. Le serveur vérifie la signature avec la clé publique `key_id` (configuration du serveur), puis `validate_for_match(server_id, match_id, now)`. Un ticket ne vaut que pour un seul match sur un seul serveur, avec au plus `MAX_CLOCK_SKEW_MS = 5000` de décalage d'horloge.

Cette vérification a lieu à la connexion, jamais dans la boucle de tick. Sur un serveur officiel (lien Core actif), seul l'effectif de l'allocation est admis, avec un ticket pour ce match et son équipe ; un client sans ticket valable est exclu au bout de 10 s. La révocation en cours de partie passera par l'événement `PLAYER_SESSION_REVOKED` ou `PLAYER_BANNED`, poussé au serveur par le Core.

## Règles de compatibilité

- Ajouter un champ : il doit être optionnel. C'est une version mineure.
- Retirer, renommer ou changer le type d'un champ : c'est une version majeure, avec une entrée `BREAKING` au changelog. Un nom retiré n'est jamais réutilisé.
- Messages de jeu (`GAME_PROTOCOL`) et transport (`TRANSPORT_VERSION`) : client et serveur doivent avoir **exactement** la même valeur. Toute modification du format sur le fil incrémente la constante.
- Modifier un message secondaire de `ps-core-protocol` n'oblige pas à recompiler la simulation ni le client : la simulation n'en dépend pas (règle vérifiée par `boundaries.toml`).
