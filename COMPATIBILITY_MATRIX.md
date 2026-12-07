# Matrice de compatibilité

Deux composants sont compatibles s'ils ont les mêmes versions de contrat ([VERSIONING.md](VERSIONING.md#versions-de-contrat)), pas s'ils ont les mêmes versions de crates.

## Release 2026.12-alpha.1 (brouillon, phase 1)

État de `main` au 7/12/2026, plus les PR de la phase 1 non fusionnées ([releases/2026.12-alpha.1.toml](releases/2026.12-alpha.1.toml)). Constantes relevées dans le code, pas de mémoire.

| Composant | Version | `TRANSPORT_VERSION` | `GAME_PROTOCOL` | Contenu | Contrats du Core | Dépend de |
|---|---|---|---|---|---|---|
| Project-s-protocol | v0.1.1, **PR #5** (heartbeat : `HeartbeatReply`, `Allocation`, `PresenceReport`) | — | — | — | **définit** `TICKET_VERSION = 1`, `PROTOCOL_VERSION = 1.0` | — |
| Project-s-netcode | v0.1.1 | **1** (définit) | — | — | — | — |
| Project-s-simulation | v0.5.0 + `5327d81` (`main`, `ClientMsg::Authenticate`, sans tag) | 1 | **2** (définit) | lit le contenu en test | — | protocol v0.1.1 |
| Project-s-engine | v0.2.0 | — | — | — | — | — |
| Project-s-content | v0.6.1 (configs `0.6.0`) | — | — | **`4b96914ac12abe50`** (définit) | — | simulation (outils) |
| Project-s-server | v0.3.0, **PR #17** (lien Core) | 1 | 2 | `4b96914ac12abe50` | tickets v1 vérifiés, heartbeat 5 s | protocol PR #5, simulation `5327d81`, contenu v0.6.1 |
| Project-s-core (privé) | `main` sans tag | — | exige le majeur 2 (`[compat]`) | exige `v0.6.1` (`[compat] content_version`) | **émet** tickets v1, reçoit heartbeat | protocol PR #5 |
| Project-s (client) | v0.1.0-alpha.10 | 1 | 2 | `4b96914ac12abe50` | client du Core : **prévu** (phase 2) | — |

Règles appliquées par le Core :
- un client dont `game_protocol` (majeur) ou `content_version` diffère de `[compat]` reçoit `INCOMPATIBLE_VERSION` à la mise en file, avec un message qui demande la mise à jour ;
- un serveur de jeu dont le heartbeat annonce un autre protocole, un autre contenu ou un build inférieur à `min_server_build` passe `incompatible` : plus aucun match ne lui est attribué ; il est signalé dans `/metrics` (`ps_core_server_info{health="incompatible"}`).

## Release 2026.11-alpha.1

| Composant | Version | `TRANSPORT_VERSION` | `GAME_PROTOCOL` | Contenu (`data_fingerprint`) | Dépend de |
|---|---|---|---|---|---|
| Project-s-protocol | v0.1.0 | — | — | — | — |
| Project-s-netcode | v0.1.0 | **1** (définit) | — | — | — |
| Project-s-simulation | v0.1.0 | 1 | **1** (définit) | lit le contenu 0.1.0 en test | protocol v0.1.0, netcode v0.1.0 |
| Project-s-engine | v0.1.1 | — | — | — | — |
| Project-s-content | v0.1.0 | — | — | **`2aa9cbf7b64f57f0`** (définit) | simulation v0.1.0 (outils) |
| Project-s-server | v0.2.0-alpha.1 | 1 | 1 | `2aa9cbf7b64f57f0` | simulation v0.1.0, netcode v0.1.0, contenu v0.1.0 |
| Project-s (client) | en cours (`refactor/repo-split`) | 1 | 1 | `2aa9cbf7b64f57f0` | simulation v0.1.0, netcode v0.1.0, engine v0.1.1, server v0.2.0-alpha.1 (lib), contenu v0.1.0 |

## Avant la migration

| Client | Serveur | Compatibles | Raison |
|---|---|---|---|
| Projet-S 0.1.0-alpha.1 | Projet-S 0.1.0-alpha.1 | oui | même commit |
| Projet-S 0.1.0-alpha.1 | Project-s-server v0.2.0-alpha.1 | oui, si le contenu est le même | aucun changement de format pendant la migration ; `TRANSPORT_VERSION` et `GAME_PROTOCOL` sont restés à 1 |

## Vérifications

- **À la connexion** : `ps-transport` compare `TRANSPORT_VERSION`. `ps-server` compare `GAME_PROTOCOL` et `data_fingerprint`, puis renvoie `Kicked` avec un message explicite en cas de différence.
- **En CI** : le serveur lance `--check` sur le contenu épinglé (`content-ref` du workflow commun), et les tests de bout en bout de `ps-netclient` démarrent un vrai `ps-server`.
- **Replays** : l'en-tête porte `data_fingerprint`. Une relecture avec un autre contenu est refusée.

## Smoke test

[`tools/smoke_core_server.py`](tools/smoke_core_server.py) (bibliothèque standard seule) démarre un Core et un serveur de jeu sur 127.0.0.1 et vérifie dans l'ordre :
1. le heartbeat arrive et le serveur est compatible ;
2. un client obsolète est refusé (`INCOMPATIBLE_VERSION`) ;
3. 10 joueurs se mettent en file et acceptent ;
4. le serveur reçoit l'allocation ;
5. un ticket est délivré ;
6. les métriques exposent le serveur.

```
python tools/smoke_core_server.py --core <ps-core> --server <projet-s-server> \
    --content <Project-s-content au tag> --content-version v0.6.1
```

Dernier passage : 7/12/2026, avec Project-s-core `cfdaf0a`, Project-s-server PR #17 et le contenu v0.6.1 : `SMOKE OK`. Il n'est pas encore lancé en CI, car le Core est privé et ses binaires ne sont pas publiés. Il est à lancer à la main avant toute release.

## Mise à jour et retour arrière

Ordre de mise à jour :
1. **Contenu**, qui change l'empreinte, et **serveurs de jeu** : publier le nouveau build, sans encore le mettre en service.
2. **Core** : changer `[compat]` (`content_version`, `game_protocol_major`, `min_server_build`), puis redémarrer. À partir de là :
   - les anciens serveurs deviennent `incompatible` et ne reçoivent plus de match ; leurs matchs en cours se terminent ;
   - les anciens clients reçoivent `INCOMPATIBLE_VERSION`.
3. **Serveurs de jeu** : redémarrer chaque serveur sur le nouveau build une fois son match terminé (`state = ready`).
4. **Client** : publier la nouvelle version.
5. Lancer le smoke test sur la nouvelle combinaison.

Retour arrière : remettre l'ancien `[compat]` dans le Core et les anciens builds de serveur. Le journal du Core reste lisible tant que `JOURNAL_FORMAT` n'a pas changé (Project-s-core, `docs/deployment.md`).

Une clé de ticket se remplace sans coupure : les deux clés publiques coexistent dans `public_keys` des serveurs pendant 10 minutes, durée de vie d'un ticket.

## Ajouter une ligne

À chaque release globale (`releases/*.toml`) :
1. Ajouter une section.
2. Recopier les constantes depuis le code des tags publiés, pas de mémoire.
3. Si une constante change, marquer en **gras** les composants qui doivent suivre.
