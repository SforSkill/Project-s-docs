# Audit de complétude de Project S (07/12/2026)

Fichier généré depuis `audit/tools/summary_template.md` par `build_registry.py` :
les chiffres viennent du registre, pas d'une estimation.

## En une phrase

Le **jeu** (moteur, simulation déterministe 128 Hz, gunplay, netcode bas niveau)
et le **calculateur de lineups** sont réels, testés et publiés. En revanche,
**aucun joueur ne peut aujourd'hui jouer en ligne avec le client publié sur le
serveur officiel (F1), ni voir ses propres statistiques (F3)**. Tout
l'écosystème compétitif (comptes, matchmaking, MMR, rangs, équipes, API) est
absent (F7), et l'analytics ne calcule que 93 métriques sur l'objectif de
300 à 500.

## Méthode et limites

- Dépôts : les 15 dépôts de SforSkill (10 publics, 5 privés), clonés le 07/12/2026,
  avec leurs branches, tags, releases, PR (147), issues et CI de `main`.
- Production : site exploré par HTTP (routes du code + sitemap, données Inertia
  de chaque page), en-têtes, robots, sitemap, .wasm servi. Serveur de jeu officiel :
  unité systemd et binaire installés sur le VPS (lecture seule).
- **Non fait, et pourquoi** : aucune compilation ni test local (VPS de production,
  95 % du disque occupé) : les résultats de test viennent de la CI GitHub et de
  l'audit du 04/12. Pas de navigateur automatisé disponible : les pages sont lues
  par leurs données Inertia (rendu SSR), pas cliquées. **Espace authentifié non
  exploré** : aucun compte Steam de test ; il est jugé par son code et ses tests.
  Pas de session de jeu humaine. Aucun accès au poste Windows de développement,
  qui détient le cahier n° 2.
- Statuts : inventaire A–Z vérifié **exigence par exigence** (636 lignes).
  Les 5211 exigences atomiques des cahiers héritent du statut de leur section
  (granularité `section`), comme dans l'audit du 04/12 : à affiner en phase 2.
- Algorithmes : voir [ALGORITHM_VALIDATION.md](ALGORITHM_VALIDATION.md). Aucun
  modèle prédictif n'est validé : il n'existe aucune donnée humaine (F8).

## Tableau par domaine (inventaire)

| Domaine | Exigences | Implémentées | Intégrées | Testées | Déployées | Validées | Manquantes |
|---|---:|---:|---:|---:|---:|---:|---:|
| A — Jeu et moteur | 33 | 32 | 24 | 33 | 33 | 0 | 0 |
| B — Netcode et matchmaking | 30 | 28 | 8 | 29 | 10 | 0 | 1 |
| C — Site officiel | 31 | 20 | 16 | 21 | 22 | 0 | 8 |
| D — Ultimate Analytics Engine | 31 | 26 | 17 | 29 | 0 | 0 | 2 |
| E — Algorithmes propriétaires | 36 | 30 | 17 | 34 | 0 | 0 | 2 |
| F — Scores et modèles | 22 | 21 | 20 | 22 | 0 | 0 | 0 |
| G — Profils et analyses des matchs | 18 | 16 | 15 | 18 | 0 | 0 | 0 |
| H — Replays | 34 | 11 | 6 | 11 | 3 | 0 | 17 |
| I — Replay & Retry | 13 | 5 | 3 | 4 | 0 | 0 | 7 |
| J — Coaching | 14 | 1 | 1 | 5 | 0 | 0 | 8 |
| K — Academy | 17 | 0 | 0 | 4 | 3 | 0 | 12 |
| L — Project S Lab | 12 | 4 | 0 | 4 | 0 | 0 | 7 |
| M — Player DNA, Role Intelligence et Skill Tree | 18 | 3 | 0 | 8 | 0 | 0 | 8 |
| N — Personal Hub | 54 | 45 | 39 | 46 | 0 | 0 | 7 |
| O — Meta Analytics | 16 | 13 | 11 | 13 | 0 | 0 | 1 |
| P — Smart Lineup Engine | 33 | 26 | 24 | 28 | 28 | 0 | 5 |
| Q — Smart Landmark Engine | 24 | 6 | 3 | 13 | 13 | 0 | 11 |
| R — Robustness Engine | 15 | 9 | 5 | 9 | 9 | 0 | 3 |
| S — Vidéos automatiques des stuffs | 24 | 1 | 0 | 2 | 3 | 0 | 21 |
| T — Console et intégration native | 27 | 8 | 9 | 12 | 11 | 0 | 15 |
| U — Lineup Knowledge Base et Lineup Mastery | 30 | 4 | 1 | 4 | 2 | 0 | 24 |
| V — Teams, Scouting et Esport | 27 | 0 | 0 | 1 | 0 | 0 | 26 |
| W — Game Intel et recherche globale | 17 | 4 | 3 | 8 | 8 | 0 | 9 |
| X — Developer Platform | 14 | 1 | 0 | 1 | 1 | 0 | 13 |
| Y — Environnement créatif | 18 | 14 | 4 | 15 | 4 | 0 | 3 |
| Z — Architecture et qualité technique | 26 | 17 | 12 | 20 | 21 | 0 | 5 |
| **Total** | **634** | **345** | **238** | **394** | **171** | **0** | **215** |

« Implémentées » = implémentation complète ; « Intégrées » = de bout en bout ;
« Testées » = au moins un test automatique ; « Déployées » = dans une release
publiée ou en production avec données réelles ; « Validées » = observé avec des
humains ou en production. Les exigences bloquées restent au dénominateur.

## Taux (inventaire)

| Taux | Valeur | Calcul |
|---|---:|---|
| Implémentation | 54,4 % | 345 / 634 (implémentation complète) |
| Intégration | 37,5 % | 238 / 634 (intégration de bout en bout) |
| Test | 62,1 % | 394 / 634 (au moins un test automatique) |
| Déploiement | 27,0 % | 171 / 634 (release publiée ou production avec données) |
| Validation | 0,0 % | 0 / 634 (humains ou production) |

Taux calculés sur les exigences des cahiers (granularité section, moins fiables) :

| Taux | Valeur | Calcul |
|---|---:|---|
| Implémentation | 33,3 % | 1569 / 4711 (implémentation complète) |
| Intégration | 25,7 % | 1212 / 4711 (intégration de bout en bout) |
| Test | 33,1 % | 1559 / 4711 (au moins un test automatique) |
| Déploiement | 7,5 % | 351 / 4711 (release publiée ou production avec données) |
| Validation | 0,0 % | 0 / 4711 (humains ou production) |

## Chiffres demandés

| Mesure | Valeur |
|---|---:|
| Fonctionnalités uniques (inventaire) | 636 |
| Exigences atomiques des cahiers rattachées | 5211 |
| Métriques uniques déclarées dans le catalogue | 170 |
| Métriques réellement calculées (tested + experimental) | 93 |
| Fonctionnalités accessibles aux joueurs (jeu publié ou site en production avec données) | 166 |
| Fonctionnalités présentes uniquement dans le code | 4 |
| Fonctionnalités développées et testées mais non déployées | 100 |
| Fonctionnalités en production **sans données réelles** (vides ou démo) | 130 |
| Fonctionnalités réellement absentes | 215 |
| Fonctionnalités nécessitant des données supplémentaires (DATA_REQUIRED) | 24 |
| Fonctionnalités bloquées par une dépendance | 4 |
| Doublons confirmés | 7 |
| Problèmes bloquants (tâches P0 du backlog) | 16 |
| Tâches du backlog de phase 2 | 604 |

Répartition des statuts de l'inventaire :

| Statut | Exigences |
|---|---:|
| ABSENT | 215 |
| PARTIAL | 90 |
| CODE_ONLY | 5 |
| API_READY | 17 |
| FRONTEND_READY | 10 |
| INTEGRATED | 7 |
| TESTED | 107 |
| DEPLOYED | 94 |
| EXPERIMENTAL | 61 |
| DATA_REQUIRED | 24 |
| BLOCKED | 4 |
| NOT_APPLICABLE | 2 |

Métriques du catalogue :

| Statut | Exigences |
|---|---:|
| ABSENT | 77 |
| TESTED | 82 |
| EXPERIMENTAL | 11 |

Exigences des cahiers :

| Statut | Exigences |
|---|---:|
| ABSENT | 1014 |
| PARTIAL | 2065 |
| CODE_ONLY | 10 |
| FRONTEND_READY | 86 |
| INTEGRATED | 26 |
| TESTED | 835 |
| DEPLOYED | 351 |
| EXPERIMENTAL | 147 |
| DATA_REQUIRED | 114 |
| BLOCKED | 63 |
| NOT_APPLICABLE | 500 |

## Problèmes bloquants (P0)

| Tâche | Problème | Dépôts |
|---|---|---|
| X-P0-01 | Mettre le serveur officiel à la version publiée (serveur v0.3.0, contenu v0.6.1, protocole 2) | server, infra |
| X-P0-02 | Réparer la capture « redline-vue-fps » du workflow Game content et republier le contenu du site | website, client |
| X-P0-03 | Écrire le Steam ID (ou l'identifiant de compte) des joueurs dans l'en-tête des replays | protocol, sim, server, client |
| X-P0-04 | Pipeline replay → ps-analyze → site (collecte, file de jobs, MATCHES_PATH) | server, analytics, website, infra |
| X-P0-05 | Avertir sur /download tant que le serveur officiel est incompatible ; tenir COMPATIBILITY_MATRIX.md à jour | website, docs |
| BL-021 | Serveurs autoritatifs : TESTED → suivant | server |
| BL-053 | Téléchargement : DEPLOYED → suivant | website |
| BL-071 | Automatisation des contenus (release → site) : PARTIAL → suivant | website |
| BL-072 | Statistiques générales (K, D, A, ADR, KAST, HS %, K/D, survie, MVP) : TESTED → suivant | analytics, website |
| BL-161 | Profils publics : FRONTEND_READY → suivant | website |
| BL-162 | Profils privés (espace joueur) : FRONTEND_READY → suivant | website |
| BL-179 | Enregistrement automatique : DEPLOYED → suivant | server, client |
| BL-461 | Compatibilité des versions : PARTIAL → suivant | server, docs |
| BL-568 | Contrats versionnés : PARTIAL → suivant | protocol, docs |
| BL-572 | Workers analytiques : ABSENT → suivant |  |
| BL-574 | Stockage des replays : PARTIAL → suivant | server |

## Principaux risques

1. **Parcours joueur cassé de bout en bout** : télécharger → rejoindre le serveur
   officiel → voir ses stats ne fonctionne à aucune étape après le téléchargement (F1, F3).
2. **Production en retard sur les releases** : le serveur officiel a 9 jours et
   5 releases de retard ; le site est bloqué sur le contenu 0.5.0 (F4). Rien ne
   surveille cet écart.
3. **Versions croisées** (F6) : un replay du jeu publié n'est pas garanti
   analysable ; le calculateur de lineups simule un état non publié du jeu.
4. **Fonctions visibles mais vides** : espace joueur, hub, profils, replay web
   et « Et si ? » sont en production sans un seul match réel ; le mode démo
   montre des matchs de bots.
5. **Valeurs non calibrées** : S-Rating, rôles, acquisition, pré-visée sont
   affichés avec la mention « expérimental », mais aucun n'est validé (F8).
6. **Sécurité** : serveur non authentifié par une clé longue durée (MITM possible),
   replays non signés, aucun anti-triche client. Pas de vulnérabilité exploitable
   nouvelle trouvée pendant cet audit.
7. **Suivi de l'état dispersé** : six documents de statut divergents ; ce registre
   propose d'être le seul (X-P1-06).

## Comparaison avec la référence cstonx.com (page publique, 07/12/2026)

| CStonx | Project S |
|---|---|
| Profils, historique, comparateur de joueurs, pages publiques | profils et historique codés, **vides** (F3) ; pas de comparateur entre joueurs |
| Analyse de démos 2D round par round, recherche dans les démos | replay 2D codé, **aucun match** en production ; pas de recherche |
| Grenades des pros avec vidéo et setpos ; Nade Solver | calculateur /lineups (moteur réel, en production) ; ni vidéos ni bibliothèque |
| Équipes, playbook, scouting, veto | absent |
| Application Windows qui détecte la partie | absent (pas de launcher) |
| Guide d'installation en 5 étapes, FAQ, page de statut, forum | instructions de téléchargement ; ni statut, ni FAQ, ni forum |
| Mode sombre/clair, recherche globale | thème unique, pas de recherche |

## Fichiers de l'audit

- [MASTER_FEATURE_REGISTRY.md](MASTER_FEATURE_REGISTRY.md), `.json`, `.csv` : registre complet.
- [IMPLEMENTATION_GAPS.md](IMPLEMENTATION_GAPS.md) : ce qui manque, par domaine.
- [DEPLOYMENT_GAPS.md](DEPLOYMENT_GAPS.md) : écarts entre code, releases et production.
- [DUPLICATION_REPORT.md](DUPLICATION_REPORT.md) : doublons et stratégie de mutualisation.
- [ALGORITHM_VALIDATION.md](ALGORITHM_VALIDATION.md) : formules, recalculs indépendants, limites.
- `IMPLEMENTATION_BACKLOG.json` : tâches de phase 2 avec dépendances et preuves attendues.
- `evidence/` : sorties brutes citées.
- `tools/` : données de l'audit et générateur (`python audit/tools/build_registry.py [--check]`).

## Critique des travaux précédents (y compris ceux de l'agent)

- L'audit du 04/12 disait le cahier n° 1 introuvable : il était dans une session
  de ce VPS. Il est désormais extrait (`sources/UA.csv`, 1 897 exigences).
- Les PR des 04 et 05/12 ont publié `GAME_PROTOCOL 2` et les commandes
  d'entraînement sans mettre à jour le serveur officiel ni la matrice de
  compatibilité : le résultat est un jeu publié qui ne peut plus rejoindre le
  serveur officiel.
- Le « parcours joueur » du Master Plan a été livré en couches (pages, hub,
  stats), sans la première brique (identité dans le replay, collecte) qui le
  rend utilisable : beaucoup de `FRONTEND_READY`, aucun `PRODUCTION_VALIDATED`.
- Les comptes « 82 métriques testées » sont exacts, mais « testé » veut dire
  « calcul conforme sur des matchs de bots », pas « valide pour des joueurs ».
