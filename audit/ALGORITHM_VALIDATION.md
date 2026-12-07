# Validation des algorithmes (07/12/2026)

Règle : rien n'est déclaré « validé » sans référence indépendante, et aucun
modèle prédictif n'est validé faute de données humaines (F8).

## 1. Recalcul indépendant (fait pendant cet audit)

Sur la fixture versionnée du site (`tests/fixtures/matches/9f1334a7…`, match de
4 bots, 6 rounds, analyse v3), un script indépendant (Python, sans code du
projet) a recalculé depuis les événements bruts :

| Grandeur | Source indépendante | Résultat |
|---|---|---|
| kills, morts, headshots | liste `kills[]` (killer, victim, headshot, team_kill) | identiques pour les 4 joueurs |
| ADR, KPR, K/D, survie, précision | dégâts, rounds, tirs | identiques (écart < 1e-9) |
| S-Rating 0.1 | réimplémentation de la formule de `rating.rs` | identique (ex. Bot 1 : 1,14) |
| dégâts infligés / reçus | somme de `damage.json` hors dégâts alliés | identiques (461/381, 662/357, 196/577, 296/300) |

**36 contrôles, 0 écart** : [evidence/independent-recompute-fixture.txt](evidence/independent-recompute-fixture.txt).

Portée : cela prouve la **cohérence interne** (les agrégats correspondent aux
événements). La justesse des événements eux-mêmes est garantie par la
re-simulation : `validate.rs` compare les compteurs à la simulation et vérifie
`final_state_hash`. Ce n'est **pas** une validation sur des joueurs humains.

## 2. Formules relues

| Algorithme | Formule | Constat |
|---|---|---|
| S-Rating 0.1 (`rating.rs`) | moyenne pondérée de 6 composantes divisées par des références (KPR 0,68 ; survie 0,32 ; ADR 75 ; KAST 0,70 ; ouvertures ; trades + clutchs) | **non calibré** (le code le dit). Les composantes kills, survie et dégâts **ne sont pas bornées** (KAST l'est de fait : ≤ 1/0,70 = 1,43), alors que ouvertures et soutien sont bornées dans [0, 2] : un joueur à 0 mort sur 5 rounds a une composante survie de 1/0,32 = 3,1 qui pèse 0,47 à elle seule. Pas d'incertitude. MIN_ROUNDS = 5 est faible |
| KAST | kill, assist, survie ou trade dans le round | conforme à la définition usuelle ; fenêtre de trade fixe |
| Trading | fenêtre fixe | le cahier UA §20 demande une fenêtre dynamique et la faisabilité du trade : non fait |
| Intervalles (Wilson, etc.) | `inference.rs` / `Inference.php` | vecteurs partagés, valeurs de référence testées : **conforme** |
| A/B, ABBA, bootstrap, bêta-binomial (`experiment.rs`) | tests sur formes closes (welch_by_hand, abba_cancels_a_linear_drift) | conforme sur cas analytiques ; **jamais exécuté sur des données réelles** |
| Robustesse des lineups (`robust.rs`) | Monte Carlo + Wilson | dénominateur corrigé le 04/12 (sim#15). `ErrorModel` = hypothèses d'erreurs humaines **non mesurées**. `tolerance_map` **sans test** |
| Score de lineup (`score.rs`) | somme pondérée | pondérations sans justification par des données |
| Rôles (`role.rs`), DNA (`dna.rs`) | parts d'équipe, axes, percentiles | seuils non calibrés ; percentiles vides (< 30 humains) |

## 3. Trajectoires des lineups ↔ simulation native

`ps-lineup/tests/fidelity.rs` : lancers plein, accroupi, lob et mi-force
identiques au moteur natif ; le .wasm donne le même résultat octet par octet sous
Node (37 981 simulations, audit du 04/12). **Limites** : seulement les lancers à
l'arrêt ; le .wasm **servi en production** vient de 444ec40 avec le contenu 0.5.0,
pas de la simulation v0.5.0 / contenu 0.6.1 du jeu publié (F6) : la parité avec le
**jeu publié** n'est pas démontrée.

## 4. Replays : états reconstruits ↔ enregistrés

Le format enregistre les entrées ; la re-simulation est vérifiée par hash
(`replay_reproduces_the_match`, `seeking_reproduces_the_recording`, goldens
d'analytics, `final_state_hash` dans chaque match.json). Déterminisme entre
plateformes : corrigé par DetMath (protocol#3) après un écart mesuré glibc
2.35 / 2.43. **Risque ouvert** : analytics est sur simulation v0.4.0, le jeu
publié sur v0.5.0 (protocole 2) ; un replay du jeu publié n'a pas été analysé
dans cet audit.

## 5. Ce qui ne peut pas être validé aujourd'hui

xD, xR, xC, WPA, DAE, TIS, DR, DCA (non implémentés), calibration de tout modèle,
transfert de l'entraînement, robustesse humaine des lineups, percentiles :
**DATA_REQUIRED** tant qu'il n'existe pas de matchs humains collectés (X-P0-03,
X-P0-04).

## 6. Unités et conventions vérifiées

- Unités Source (1 u = 2,54 cm), degrés, secondes : `weapons.toml`.
- Angles : Y vers le haut, yaw 0 = −Z, pitch positif vers le haut (`training.rs`).
- Tick 128 Hz commun au jeu, au replay et à l'analyse.
- Valeurs manquantes : le registre renvoie `null` (pas 0) quand le dénominateur est nul
  (`Comp::value`), et le site affiche « — ».
