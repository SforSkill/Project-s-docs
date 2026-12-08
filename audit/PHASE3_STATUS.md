# Phase 3 : état des tâches BL-179 à BL-286 (8/12/2026)

Domaines H (replays), I (Replay & Retry), J (coaching), K (Académie), L (Lab) et M (ADN, rôles, arbre de compétences). Source des tâches : `IMPLEMENTATION_BACKLOG.json`. Ce fichier ne modifie pas le registre généré : il donne l’état après la phase 3.

PR de la phase 3 : Project-s-protocol#6, Project-s-simulation#18, Project-s-server#18, Project-s-analytics#8, Project-s-website#17, Project-S#41 (client).

Statuts : `IMPLEMENTED` = code, tests et doc dans une PR (reste la fusion et la vérification en production) ; `PARTIAL` = une partie livrée ; `DATA_REQUIRED` = algorithme livré, données humaines nécessaires ; `NOT_DONE` = non fait (voir `TODO.md` sur la branche `to-do`).

| Statut | Tâches |
|---|---|
| DATA_REQUIRED | 9 |
| IMPLEMENTED | 49 |
| NOT_DONE | 20 |
| PARTIAL | 30 |

| Tâche | Registre | P | Titre | Statut | Preuve | Reste |
|---|---|---|---|---|---|---|
| BL-179 | H-001 | P0 | Enregistrement automatique | PARTIAL | server#18 : replays d’entraînement enregistrés à part (origine) | collecte centrale en production (F3) |
| BL-180 | H-002 | P3 | Format natif versionné (.psrp) | IMPLEMENTED | protocol#6 (PSRP v2), server#18 (signature Ed25519) | fusion ; clé de signature en production |
| BL-181 | H-003 | P3 | Snapshots (état) | IMPLEMENTED | simulation#18 : hash profond de l’état natif toutes les 128 ticks, Timeline | fusion |
| BL-182 | H-004 | P3 | Keyframes | PARTIAL | protocol#6 : index par tick ; simulation#18 : hash d’état persisté | l’état complet n’est pas persisté (il est reconstruit par simulation) |
| BL-183 | H-006 | P3 | Compression | IMPLEMENTED | protocol#6 : blocs DEFLATE, index temporel | fusion |
| BL-184 | H-007 | P3 | Index temporels | IMPLEMENTED | protocol#6 : blocs DEFLATE, index temporel | fusion |
| BL-185 | H-008 | P1 | Replay 2D | DATA_REQUIRED | inchangé ; mode exact ajouté (website#17) | matchs humains en production (F3) |
| BL-186 | H-009 | P2 | Replay 3D texturé | IMPLEMENTED | website#17 : Scene3D texturé (UBC + UAL, AR-7), caméras libre, aérienne, 3e et 1re personne, spectateur auto, grenade, cinématique | fusion ; vérification visuelle en production |
| BL-187 | H-010 | P2 | Vue première personne | IMPLEMENTED | website#17 : Scene3D texturé (UBC + UAL, AR-7), caméras libre, aérienne, 3e et 1re personne, spectateur auto, grenade, cinématique | fusion ; vérification visuelle en production |
| BL-188 | H-011 | P3 | Vue troisième personne | IMPLEMENTED | website#17 : Scene3D texturé (UBC + UAL, AR-7), caméras libre, aérienne, 3e et 1re personne, spectateur auto, grenade, cinématique | fusion ; vérification visuelle en production |
| BL-189 | H-012 | P1 | Caméra libre | IMPLEMENTED | website#17 : Scene3D texturé (UBC + UAL, AR-7), caméras libre, aérienne, 3e et 1re personne, spectateur auto, grenade, cinématique | fusion ; vérification visuelle en production |
| BL-190 | H-013 | P1 | Vue aérienne | IMPLEMENTED | website#17 : Scene3D texturé (UBC + UAL, AR-7), caméras libre, aérienne, 3e et 1re personne, spectateur auto, grenade, cinématique | fusion ; vérification visuelle en production |
| BL-191 | H-014 | P1 | Suivi des joueurs | IMPLEMENTED | website#17 : Scene3D texturé (UBC + UAL, AR-7), caméras libre, aérienne, 3e et 1re personne, spectateur auto, grenade, cinématique | fusion ; vérification visuelle en production |
| BL-192 | H-015 | P3 | Suivi des équipements | PARTIAL | website#17 : arme dans la liste 2D ; modèle AR-7 en 3D | un modèle par arme tenue |
| BL-193 | H-016 | P3 | Trajectoires | IMPLEMENTED | website#17 : tirs, impacts, hitboxes natives, dégâts (mode exact) | fusion |
| BL-194 | H-017 | P3 | Impacts | IMPLEMENTED | website#17 : tirs, impacts, hitboxes natives, dégâts (mode exact) | fusion |
| BL-195 | H-018 | P3 | Hitboxes (replay) | IMPLEMENTED | website#17 : tirs, impacts, hitboxes natives, dégâts (mode exact) | fusion |
| BL-196 | H-019 | P3 | Dégâts (replay) | IMPLEMENTED | website#17 : tirs, impacts, hitboxes natives, dégâts (mode exact) | fusion |
| BL-197 | H-020 | P3 | Cônes de vision | PARTIAL | inchangé | FOV réel des cônes |
| BL-198 | H-021 | P1 | Timeline commune 2D/3D | IMPLEMENTED | website#17 : horloge commune 2D/3D, vue et caméra dans l’URL | fusion |
| BL-199 | H-022 | P1 | Sélection des rounds | IMPLEMENTED | existant | — |
| BL-200 | H-023 | P3 | Sélection des événements | PARTIAL | inchangé (marqueurs de kills) | autres événements |
| BL-201 | H-024 | P3 | Annotations | NOT_DONE | — | Replay Studio : annotations, notes, marqueurs, tags, favoris, collections, playlists, clips |
| BL-202 | H-025 | P3 | Notes (replay) | NOT_DONE | — | Replay Studio : annotations, notes, marqueurs, tags, favoris, collections, playlists, clips |
| BL-203 | H-026 | P3 | Marqueurs | NOT_DONE | — | Replay Studio : annotations, notes, marqueurs, tags, favoris, collections, playlists, clips |
| BL-204 | H-027 | P3 | Favoris (replay) | NOT_DONE | — | Replay Studio : annotations, notes, marqueurs, tags, favoris, collections, playlists, clips |
| BL-205 | H-028 | P3 | Collections (replay) | NOT_DONE | — | Replay Studio : annotations, notes, marqueurs, tags, favoris, collections, playlists, clips |
| BL-206 | H-029 | P3 | Playlists | NOT_DONE | — | Replay Studio : annotations, notes, marqueurs, tags, favoris, collections, playlists, clips |
| BL-207 | H-030 | P3 | Clips | NOT_DONE | — | Replay Studio : annotations, notes, marqueurs, tags, favoris, collections, playlists, clips |
| BL-208 | H-031 | P1 | Highlights automatiques | PARTIAL | highlights détectés (existant) | montage en clips |
| BL-209 | H-032 | P3 | Export vidéo | NOT_DONE | — | export vidéo |
| BL-210 | H-033 | P2 | Partage (replay) | PARTIAL | website#17 : lien de moment avec vue et caméra | partage d’une sélection, droits |
| BL-211 | H-034 | P3 | Rétention | NOT_DONE | — | politique de rétention |
| BL-212 | H-035 | P2 | Lecteur de replay dans le client | IMPLEMENTED | Project-S#41 : replay_play, --play-replay ; server#18 : --playback | fusion |
| BL-213 | I-001 | P2 | Reprise d'une situation réelle | IMPLEMENTED | server#18 + Project-S#41 : replay_retry, takeover, état natif complet restauré | fusion ; test par un humain |
| BL-214 | I-002 | P2 | Restauration d'un état jouable | IMPLEMENTED | server#18 + Project-S#41 : replay_retry, takeover, état natif complet restauré | fusion ; test par un humain |
| BL-215 | I-003 | P2 | Checkpoints | IMPLEMENTED | simulation#18 : checkpoints, record_branch | fusion |
| BL-216 | I-004 | P2 | Branching Replay Engine | IMPLEMENTED | simulation#18 : checkpoints, record_branch | fusion |
| BL-217 | I-005 | P3 | Ghost Replay | IMPLEMENTED | simulation#18 + server#18 : adversaires recorded (ghost) ou reactive (bots) | fusion |
| BL-218 | I-006 | P3 | Reactive Bots | IMPLEMENTED | simulation#18 + server#18 : adversaires recorded (ghost) ou reactive (bots) | fusion |
| BL-219 | I-007 | P3 | Behaviour Simulation | PARTIAL | simulation#18 : Behaviour et variations dans la simulation | pas encore exposés dans le client ni sur le site |
| BL-220 | I-008 | P3 | Scenario Variations | PARTIAL | simulation#18 : Behaviour et variations dans la simulation | pas encore exposés dans le client ni sur le site |
| BL-221 | I-009 | P2 | Comparaison des alternatives | DATA_REQUIRED | inchangé (whatif) | matchs humains |
| BL-222 | I-010 | P2 | Lancement depuis le site | PARTIAL | website#17 : scénario jouable dans le navigateur, téléchargeable avec la commande de lancement | gestionnaire d’URL du jeu (lancement en un clic) |
| BL-223 | I-011 | P2 | Lancement depuis le jeu | IMPLEMENTED | Project-S#41 : commande scenario, --play-scenario | fusion |
| BL-224 | I-012 | P3 | Transformation en exercice | IMPLEMENTED | analytics#8 (scenario_gen) + website#17 (Académie) | fusion |
| BL-225 | I-013 | P2 | Isolation des statistiques compétitives | IMPLEMENTED | server#18 (origine, Core refusé) + analytics#8 (ingestion refuse les replays d’entraînement) + website#17 (entraînement local) | fusion |
| BL-226 | J-001 | P2 | Rapports post-match | PARTIAL | inchangé (coach 0.1 sur le site) | afficher le coach v1 |
| BL-227 | J-002 | P2 | Forces et faiblesses | DATA_REQUIRED | inchangé | percentiles (F8) |
| BL-228 | J-003 | P2 | Erreurs récurrentes | PARTIAL | analytics#8 : progress.rs (erreurs récurrentes, rapports de période, régressions, avec confiance) | affichage sur le site |
| BL-229 | J-004 | P2 | Causes des morts | PARTIAL | analytics#8 : causes des morts utilisées par le Scenario Generator | page dédiée |
| BL-230 | J-005 | P3 | Analyse des décisions | NOT_DONE | — | analyse des décisions |
| BL-231 | J-006 | P2 | Recommandations contextualisées | PARTIAL | inchangé | — |
| BL-232 | J-007 | P2 | Replays associés | PARTIAL | exemples avec round et tick (progress.rs), liens de moment existants | lien depuis le coach v1 |
| BL-233 | J-008 | P3 | Rapports périodiques | PARTIAL | analytics#8 : progress.rs (erreurs récurrentes, rapports de période, régressions, avec confiance) | affichage sur le site |
| BL-234 | J-009 | P2 | Objectifs | PARTIAL | inchangé | — |
| BL-235 | J-010 | P3 | Programmes d'entraînement | PARTIAL | analytics#8 : curriculum (training.rs) | programme affiché et suivi |
| BL-236 | J-011 | P3 | Détection des régressions | PARTIAL | analytics#8 : progress.rs (erreurs récurrentes, rapports de période, régressions, avec confiance) | affichage sur le site |
| BL-237 | J-012 | P3 | Assistant analytique personnel | NOT_DONE | — | assistant analytique |
| BL-238 | J-013 | P3 | Interrogation des statistiques en langage naturel | NOT_DONE | — | requête en langage naturel → widget |
| BL-239 | J-014 | P2 | Génération de dashboards personnalisés | NOT_DONE | — | génération de tableaux de bord depuis les données |
| BL-240 | K-001 | P2 | Aim Trainer web | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-241 | K-002 | P2 | Aim Trainer natif | IMPLEMENTED | Project-S#41 + server#18 : scénarios joués dans le jeu, résultat dans .attempt.json | fusion |
| BL-242 | K-003 | P3 | Flick Trainer | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-243 | K-004 | P3 | Tracking Trainer | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-244 | K-005 | P2 | Recoil Simulator | IMPLEMENTED | website#17 : exercice de recul interactif, motif par arme, mesure du contrôle | fusion |
| BL-245 | K-006 | P3 | Movement Trainer | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-246 | K-007 | P3 | Counter-strafe Trainer | PARTIAL | website#17 : exercice de counter-strafe | mesure du taux de tirs à l’arrêt dans le résultat |
| BL-247 | K-008 | P2 | Crosshair Generator | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-248 | K-009 | P2 | Map Explorer 2D | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-249 | K-010 | P3 | Map Explorer 3D | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-250 | K-011 | P3 | Scenario Generator | IMPLEMENTED | analytics#8 : scenario_gen, intelligence.json ; website#17 : scénarios jouables | fusion |
| BL-251 | K-012 | P2 | Entraînements générés depuis les erreurs | IMPLEMENTED | analytics#8 : scenario_gen, intelligence.json ; website#17 : scénarios jouables | fusion |
| BL-252 | K-013 | P3 | Difficulté adaptative | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-253 | K-014 | P3 | Répétition espacée | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-254 | K-015 | P3 | Classements (Academy) | NOT_DONE | — | classements (stockage serveur des résultats) |
| BL-255 | K-016 | P3 | Records (Academy) | IMPLEMENTED | website#17 : Académie (exercices joués par ps-sim-wasm, réticule, explorateur 2D/3D, difficulté adaptative, révisions, records) | fusion |
| BL-256 | K-017 | P3 | Mesure du transfert vers les matchs réels | DATA_REQUIRED | analytics#8 : transfer (différence des différences sur les matchs) | matchs humains avant et après |
| BL-257 | L-001 | P3 | Comparaison des sensibilités | PARTIAL | website#17 : comparaison des sensibilités (cm/360) | expérience reliée au Lab |
| BL-258 | L-002 | P3 | Comparaison des crosshairs | NOT_DONE | — | interface du Lab pour ces comparaisons |
| BL-259 | L-003 | P3 | Comparaison des résolutions | NOT_DONE | — | interface du Lab pour ces comparaisons |
| BL-260 | L-004 | P3 | Comparaison des configurations | NOT_DONE | — | interface du Lab pour ces comparaisons |
| BL-261 | L-005 | P3 | Comparaison des routines | NOT_DONE | — | interface du Lab pour ces comparaisons |
| BL-262 | L-006 | P3 | Expériences A/B | PARTIAL | analytics#8 : lab.rs (A/B, ABBA, blocs, washout, effet, incertitude) | interface et données d’entraînement appariées |
| BL-263 | L-007 | P3 | Tests croisés (ABBA) | PARTIAL | analytics#8 : lab.rs (A/B, ABBA, blocs, washout, effet, incertitude) | interface et données d’entraînement appariées |
| BL-264 | L-008 | P3 | Randomisation | PARTIAL | analytics#8 : lab.rs (A/B, ABBA, blocs, washout, effet, incertitude) | interface et données d’entraînement appariées |
| BL-265 | L-009 | P3 | Historique des expériences | PARTIAL | analytics#8 : lab::Record | stockage et affichage |
| BL-266 | L-010 | P3 | Mesure de progression (Lab) | NOT_DONE | — | mesure de progression du Lab |
| BL-267 | L-011 | P3 | Incertitude (Lab) | PARTIAL | analytics#8 : lab.rs (A/B, ABBA, blocs, washout, effet, incertitude) | interface et données d’entraînement appariées |
| BL-268 | L-012 | P3 | Comparaison avant/après | PARTIAL | analytics#8 : transfer (avant/après) | relier à une expérience |
| BL-269 | M-001 | P3 | Signature comportementale | DATA_REQUIRED | inchangé | percentiles (F8) |
| BL-270 | M-002 | P3 | Styles de jeu | DATA_REQUIRED | analytics#8 : dna::styles (GMM + BIC, traits, profils mixtes), cluster.rs | population de joueurs humains (≥ 30) |
| BL-271 | M-003 | P3 | Profils mixtes | DATA_REQUIRED | analytics#8 : dna::styles (GMM + BIC, traits, profils mixtes), cluster.rs | population de joueurs humains (≥ 30) |
| BL-272 | M-004 | P3 | Clustering | DATA_REQUIRED | analytics#8 : dna::styles (GMM + BIC, traits, profils mixtes), cluster.rs | population de joueurs humains (≥ 30) |
| BL-273 | M-005 | P3 | Compatibilité entre joueurs | PARTIAL | inchangé | — |
| BL-274 | M-006 | P3 | Synergie | NOT_DONE | — | synergie |
| BL-275 | M-007 | P3 | Détection dynamique des rôles | IMPLEMENTED | analytics#8 : roles 1.0 (10 rôles, probabilités par action, phase, round, côté, match) | calibration sur matchs humains ; affichage |
| BL-276 | M-008 | P3 | Détection par action, round et match | IMPLEMENTED | analytics#8 : roles 1.0 (10 rôles, probabilités par action, phase, round, côté, match) | calibration sur matchs humains ; affichage |
| BL-277 | M-009 | P3 | Comparaison contextualisée par rôle | PARTIAL | analytics#8 : compare_in_role | affichage |
| BL-278 | M-010 | P3 | Arbre de compétences (moteur) | IMPLEMENTED | analytics#8 : skilltree.rs + skill-tree.json (14 compétences) ; website#17 : widget skill_tree | fusion |
| BL-279 | M-011 | P3 | Compétences mécaniques | IMPLEMENTED | analytics#8 : skilltree.rs + skill-tree.json (14 compétences) ; website#17 : widget skill_tree | fusion |
| BL-280 | M-012 | P3 | Compétences tactiques | IMPLEMENTED | analytics#8 : skilltree.rs + skill-tree.json (14 compétences) ; website#17 : widget skill_tree | fusion |
| BL-281 | M-013 | P3 | Compétences collectives | IMPLEMENTED | analytics#8 : skilltree.rs + skill-tree.json (14 compétences) ; website#17 : widget skill_tree | fusion |
| BL-282 | M-014 | P3 | Progression réelle | DATA_REQUIRED | analytics#8 : skilltree::history | matchs humains dans le temps |
| BL-283 | M-015 | P3 | Exercices associés | IMPLEMENTED | analytics#8 : skilltree.rs + skill-tree.json (14 compétences) ; website#17 : widget skill_tree | fusion |
| BL-284 | M-016 | P3 | Replays associés (skill tree) | PARTIAL | replay_tags dans l’arbre | lien vers les instants de replay |
| BL-285 | M-017 | P3 | Niveaux de maîtrise | IMPLEMENTED | analytics#8 : skilltree.rs + skill-tree.json (14 compétences) ; website#17 : widget skill_tree | fusion |
| BL-286 | M-018 | P3 | Niveaux de confiance | IMPLEMENTED | analytics#8 : skilltree.rs + skill-tree.json (14 compétences) ; website#17 : widget skill_tree | fusion |
