# Phase 4 : rapport final (8/12/2026)

Smart Lineup, repères, robustesse, vidéos, console et base de connaissances. Tâches BL-357 à BL-492 (domaines P, Q, R, S, T, U) et X-P1-07 ; état tâche par tâche dans [`PHASE4_STATUS.md`](PHASE4_STATUS.md).

PR : Project-s-simulation#19, Project-s-server#19, Project-S#43 (client), Project-s-analytics#9, Project-s-website#18. Rien n’est fusionné ni déployé par ce travail.

Toutes les mesures ci-dessous ont été faites sur la machine de développement (Haswell 4 cœurs, sans GPU), le 8/12/2026, avec le contenu v0.6.1 sauf mention contraire.

## Une seule physique

Le moteur de lineups (`ps-lineup`) appelle le code natif de la simulation (grenades, mouvement, collisions) ; le site utilise le même code compilé en WebAssembly (`ps-lineup-wasm`, 1 199 186 octets, version `v0.5.0-10-g81721f8`). Aucune deuxième physique.

Fidélité vérifiée par `ps-lineup video-check`, qui rejoue chaque lineup dans une `Sim` d’entraînement complète avec de vrais boutons :

| Lineup (de_foundry) | Mouvement | Ticks natifs | Trajectoire | Détonation |
|---|---|---|---|---|
| d71f933a76fcb33e | immobile | 219 | identique bit à bit | identique |
| 63c50a780e21fd98 | immobile | 203 | identique bit à bit | identique |
| 07c294a48bfd7734 | immobile | 214 | identique bit à bit | identique |
| e3ebcb595510fabd | sauté (relâché 16 ticks après le saut) | 314 | identique bit à bit | identique |
| b208c679c8a1db2b | sauté (16 ticks) | 602 | identique bit à bit | identique |
| 4ccb491b5257f789 | sauté (16 ticks) | 262 | identique bit à bit | identique |

Import depuis un replay (`ps-lineup replay`) : erreur < 1e-3 u, même détonation (test `replay_throws_are_imported_exactly`, lancer immobile et sauté).

## Recherche : mesures

`ps-lineup bench`, 4 threads, budget 200 000 simulations, fumée vers le centre d’un site (rayon 128 u), départ du spawn d’attaque :

| Carte | Temps | Simulations/s | Solutions | Entièrement ancrées | Meilleure qualité | Robustesse simulée du meilleur |
|---|---|---|---|---|---|---|
| de_foundry | 3,75 s | 48 500 | 10 | 3 | 0,82 | 1,00 |
| de_kovna | 3,87 s | 51 300 | 10 | 10 | 0,81 | 1,00 |
| ps_citadel | 3,72 s | 50 900 | 10 | 10 | 0,85 | 0,94 |
| aim_redline_ps | 3,95 s | 50 200 | 10 | 3 | 0,78 | 1,00 |

Le cache évite 197 à 22 897 simulations par recherche. Avant le correctif `LineupWorld::floors`, une recherche sur toute la carte commençait dans le *clip* de toit et ne trouvait aucun repère (audit du 4/12 : « ps_citadel : 0 solution ancrée ») ; ps_citadel donne maintenant 10 solutions entièrement ancrées.

Repères de position sur toute la carte (debout, pas de 48 u) et candidats de visée :

| Carte | Repères de position | Candidats de visée |
|---|---|---|
| de_foundry | 238 | 622 |
| de_kovna | 163 | 453 |
| ps_citadel | 121 | 271 |
| aim_redline_ps | 162 | 396 |
| ps_aim_duel | 91 | — |
| ps_training_lab | 81 | — |
| ps_duel_lab | 43 | — |

Dans le navigateur, une recherche « rapide » (au plus 40 000 lancers, un thread) prend environ 5 s sur cette machine chargée (test `tests/js/lineup.test.ts`).

## Robustesse : ce que les taux veulent dire

Les taux de réussite sont **simulés** : Monte Carlo sur un modèle d’erreur humaine (position, visée, timing, posture, type de lancer) dont tous les paramètres sont des hypothèses. Aucune tentative humaine n’a encore été mesurée (`calibrate` en demande au moins 200). Le site affiche « fiabilité simulée » avec l’intervalle de Wilson et le nombre d’essais, et la note « ce n’est pas une garantie ».

Constat : pour d71f933a76fcb33e, 138 tirages tombaient dans un mur (position impossible) pour 45 essais valides. Ils sont exclus du dénominateur et comptés à part (`invalid`) ; le taux affiché porte sur 45 essais. Un lineup collé à un coin perd donc beaucoup de tirages : à revoir (tirer la position dans l’espace libre plutôt que de rejeter).

Constat : un lineup sauté a été classé « facile ». Les seuils de difficulté ne sont pas calibrés ; la difficulté observée remplace l’estimation après 20 tentatives.

## Repères de visée : vérification sur rendu réel

Le Crosshair Anchor Engine choisit ses repères dans la géométrie et les matériaux de la carte ; il ne décrit jamais un décalque ni un prop qu’il ne connaît pas. La vérification se fait sur de vraies images du client.

Lineup d71f933a76fcb33e, repère « coin convexe » (-864, 192, -672), vue exacte du `setang`, images **sans surimpression** (`--capture-lineup --clean`) :

| Image | Pixel projeté | Contraste | Harris | Shi-Tomasi | FAST | Lignes | Unicité | Score | Stabilité |
|---|---|---|---|---|---|---|---|---|---|
| 960x540 | (480, 270) | 0,62 | 0,00 | 0,026 | 4,4 | 1 | 0,06 | 0,59 | — |
| 1920x1080 | (960, 540) | 0,61 | 0,00 | 0,015 | 4,4 | 1 | 0,06 | 0,59 | 0,95 |

Le repère existe et tombe au pixel près sur le sommet du toit gris, contrasté contre le ciel et stable d’une résolution à l’autre. Mais c’est un angle très ouvert : l’image y voit une arête plutôt qu’un coin (Harris 0, une ligne), peu distincte le long de l’arête (unicité 0,06). La géométrie dit « coin », l’image dit « arête nette ». À corriger dans le moteur : écarter ou déclasser les coins dont l’angle projeté est trop ouvert.

Une première mesure sur une image de la vidéo donnait un score de 0,72 : le réticule et la surbrillance dessinés exactement sur le repère faussaient l’analyse. C’est pour cela que le mode `--clean` existe ; seules les images propres comptent.

## Vidéos réellement générées

Rendues le 8/12/2026 par `tools/lineup_render.py` (client de Project-S#43, Xvfb, rendu logiciel), contenu v0.6.1, 960x540, 24 images/s. Fichiers dans [`evidence/phase4/`](evidence/phase4/) :

| Lineup | Coupe | Images | Durée | Rendu | Encodage | Vérification physique | Fichier |
|---|---|---|---|---|---|---|---|
| d71f933a76fcb33e (fumée, immobile, lob) | courte | 236 | 9,8 s | 1 495 s* | 38 s | bit à bit | `d71f933a76fcb33e-short.mp4` |
| d71f933a76fcb33e | explicative | 352 | 14,7 s | 686 s | 54 s | bit à bit | `d71f933a76fcb33e-full.mp4` |
| e3ebcb595510fabd (fumée, sautée, lancer plein) | courte | 254 | 10,6 s | 591 s | 40 s | bit à bit | `e3ebcb595510fabd-short.mp4` |

\* rendue pendant une compilation du client ; seule, la même vidéo prenait 588 s (premier rendu, avant la correction des caméras).

Chaque vidéo existe aussi en webm (VP9), avec miniature, carte de partage 1200x630 (`*-card.jpg`), captures et `manifest.json` (clé de cache, durée, vérification physique). Chapitres : 1. Rejoindre la position (depuis le spawn), 2. Placement, 3. Le repère, 4. Visée, 5. Lancer (vue subjective, réticule), 6. Trajectoire (vue extérieure, trace, rebonds), 7. Résultat (fumée à son rayon réel). Surimpressions : `setpos`, `setang`, posture, type de lancer, mouvement, coordonnées du repère, robustesse **simulée**, difficulté **estimée**, durée de vol.

Défauts trouvés en regardant les images, corrigés avant ces rendus : surimpression décalée d’une image, caméra extérieure bouchée par un prop (caméras vérifiées contre la collision puis contre les boîtes des props d’habillage), grenade dessinée trop grosse. Le premier rendu (`8b79d191…`) est remplacé.

Pipeline (`tools/lineup_render.py`, client Project-S) : vérification physique (`video-check`), rendu image par image du vrai client sous Xvfb (`nice -n 19`, jamais sur un serveur de jeu), validation des images (nombre, taille, variance), encodage mp4 (x264) et webm (VP9), miniature, carte de partage 1200x630, captures, `manifest.json`, cache par clé de contenu, trois essais avec attente. Le site les attache avec `lineups:attach-video`.

## Limites

- **Pas de GPU** : rendu logiciel (llvmpipe), 2 à 3 s par image à 960x540. Une vidéo courte demande environ 10 min, une vidéo explicative plus de 20 min. Un GPU est nécessaire pour produire les vidéos de toute une bibliothèque.
- **Vidéos** : pas de bras ni d’arme en vue subjective ; la grenade est une sphère de 2 u.
- **Cadrage** : les caméras extérieures voient le lancer (collision de la carte et boîtes des props d’habillage), mais rien n’empêche encore une caméra de se placer tout près d’un prop : sur d71f933a76fcb33e, un touret occupe le coin bas droit du plan « Trajectoire ».
- **Habillage creux** : sur de_foundry, d71f933a76fcb33e se tient sur une caisse dont le modèle GLB est creux alors que la collision est pleine. Le joueur semble debout sur du vide dans la vidéo. C’est un défaut de contenu (rendu ≠ collision), pas du moteur.
- **Calibration** : erreurs humaines, poids de qualité, seuils de difficulté et de maîtrise sont des hypothèses ; aucune donnée humaine (F8).
- **Bibliothèque d’équipe** (U-002) : bloquée, le site n’a pas de domaine « équipes ».
- **Décalques** (Q-011) : non utilisés, la simulation ne les connaît pas.
- **Serveur officiel** : toujours en protocole 1 (F1) ; les commandes d’entraînement de la phase 4 attendent un déploiement.
- **Course** : le Monte Carlo ne perturbe pas la course elle-même (direction, durée), seulement le timing du relâchement.
