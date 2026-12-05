# Intelligence, replay et lineups : audit et plan

Cahier des charges « Advanced Intelligence, Replay & Smart Lineup Engine »
(décembre 2026). Ce document dit, pour chaque fonctionnalité, ce qui existe,
où elle doit vivre pour ne rien dupliquer, et ce qui la bloque. Règle
commune : une seule physique (`Project-s-simulation`), un seul format de
replay (`.psrp`, `ps-sim-net`), un seul moteur de statistiques
(`Project-s-analytics`), un seul espace utilisateur (le hub personnel du
site).

## État de départ (audit du 4 décembre 2026)

| Brique | Existe | Où |
|---|---|---|
| Physique, grenades, fumées | oui, déterministe 128 Hz | `Project-s-simulation` (`ps-sim`) |
| Replays `.psrp` et re-simulation | oui | `ps-sim-net`, `Project-s-analytics` |
| Registre de métriques | 82 testées, 11 expérimentales, 77 prévues | `Project-s-analytics` |
| Hub personnel, widgets, révisions | oui (privé) | `Project-s-website` + analytics |
| Replay 2D, viewer 3D schématique | oui | `Project-s-website` |
| Comptes, Core, base de données joueurs | **non** | [core.md](core.md) |
| Données de joueurs humains | **non** : matchs de bots uniquement | — |
| Modèles probabilistes calibrés | **non** (outils statistiques écrits et testés, rien de calibré) | `Project-s-analytics` |
| Commandes `setpos`/`setang`/`setstance` | **en revue (PR)** : simulation, serveur et client ; protocole de jeu 2 | `ps-sim::training` ; Project-s-simulation#13, Project-s-server#13, Project-S#38 |

Audit critique et matrice d'exigences du 4 décembre 2026 : [../audit/README.md](../audit/README.md).

## Fonctionnalités

| # | Fonctionnalité | État | Où | Prérequis / blocage |
|---|---|---|---|---|
| 1 | Moteur de lineups (recherche, modes, budget, annulation, progression) | **Implémenté, testé** (fidélité au bit près) | `ps-lineup` | — ; modes « en course » et « sauté » non commencés |
| 2 | Smart Landmark Engine (repères position/visée) | **Implémenté, testé**, géométrie seule | `ps-lineup::anchors` | textures/props inconnus de la simulation |
| 3 | Robustesse Monte Carlo, IC, tolérances | **Implémenté, testé** ; erreurs humaines **non calibrées** | `ps-lineup::robust` | tests de reproduction humains |
| 4 | Base de connaissance des lineups (états, dédup, revalidation par hash) | **Partiel** : format, id par contenu, `revalidate` | `ps-lineup::export` | stockage, validation communautaire : Core + comptes |
| 5 | Simulateur de lineups dans le navigateur | **Implémenté, testé** : `.wasm` identique au natif octet par octet sous Node (37 981 simulations en 921 ms) | `ps-lineup-wasm` ; calculateur `/lineups` de `Project-s-website` (worker, CSP limitée à la page, test e2e) | `.wasm` du site à recompiler depuis une release de la simulation ; lancers en course et sautés |
| 6 | Commandes console `setpos`, `setang`, `setstance`, `getpos` | **Implémenté, testé côté simulation** : refus hors entraînement, bot, mort, mur, hors carte, NaN ; lineup reproduit au bit près ; revue de sécurité faite | `ps-sim::training`, `SimInput::Teleport` Serveur et client écrits et testés, en revue : `ClientMsg::Training` / `ServerMsg::Placement` (`GAME_PROTOCOL = 2`), slot de la connexion, débit borné, refus nettoyés (Project-s-server#13, Project-S#38, `docs/training-commands.md` du serveur). Avant fusion : publier une version de la simulation et y repointer serveur et client. `lookat`, `lineup_load` non commencés |
| 7 | Replay et retry contrefactuel (branchement) | **Implémenté, testé** : seeking au hash près, divergence déterministe, plafonds anti-replay hostile | `ps-sim-net::branch` | section « Et si ? » (rejeu des morts) du site en revue (Project-s-website#13) |
| 8 | Laboratoire A/B, ABBA, bootstrap, bayésien | **Implémenté, testé** sur formes closes ; **en attente de données humaines** | `ps-analytics::experiment` | données humaines appariées ; interface non commencée |
| 9 | Player DNA | **Implémenté, testé** ; percentiles vides tant qu'il n'y a pas 30 joueurs humains | `ps-analytics::dna` | comptes + matchs humains |
| 10 | Skill Tree | **Moteur implémenté, testé** (prérequis, cycles, statuts) ; arbre et seuils non écrits | `ps-analytics::skills` | contenu de l'arbre, calibrage, hub |
| 11 | Role Intelligence | **Implémenté, testé** (parts d'équipe) ; seuils **non calibrés** | `ps-analytics::role` | matchs humains en équipe |
| 12 | Génération d'entraînements | **Implémenté, testé** (table conseils/ADN → exercices) | `ps-analytics::drills` ; affiché par le site (section Intelligence, en revue) | exercices à créer dans le mode entraînement ; commandes (#6) en revue |
| 13 | Data Quality Engine et lignage | **Implémenté, testé** : gravités, éligibilité aux populations, lignée et détection d'analyse périmée | `ps-analytics::quality` | branché dans `analyze` (Project-s-analytics#6) et affiché par le site (Project-s-website#13), en revue |
| 14 | API publique et SDK Rust/TS/Python | Non commencé | Core | Core, comptes, droits, quotas |
| 15 | Générateur de vidéos 3D | Non commencé | site (viewer) ou outil hors ligne | vrai viewer 3D (aujourd'hui schématique), assets |
| — | Intégration Hub et Widget Registry | Non commencé pour les lineups | site + analytics | widget « mes lineups » : stockage par compte |

## Ordre proposé

1. ~~Commandes console d'entraînement (#6)~~ (écrites, revue de sécurité faite,
   en PR) : elles rendent les lineups utilisables et permettent de calibrer
   la robustesse (#3).
2. Tests de reproduction humains → remplacer `ErrorModel` par les écarts
   mesurés.
3. ~~`ps-lineup` en WASM (#5) dans le site~~ (fait : `/lineups`), puis widget du hub.
4. ~~Instantané d'état dans `Sim` → replay contrefactuel (#7)~~ (fait ; exposé
   dans le site, en PR).
5. Après le Core et les premiers matchs humains : #8 à #14.

## Problème trouvé pendant l'audit

`UserCmd::segments` (ps-types) initialise `prev_buttons` avec
`buttons_start` : un relâchement codé en changeant seulement `buttons_start`
fait de tout lancer un lancer plein. Détail et contournement :
`Project-s-simulation/docs/lineup-engine.md`, « Problème connu ». À vérifier
dans le client.
