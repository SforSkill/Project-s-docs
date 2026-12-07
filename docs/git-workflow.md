# Branches, PR et releases

S'applique à chaque dépôt de l'écosystème ; chaque dépôt a sa propre PR de release et ses propres tags.

Modèle trunk-based : une seule branche permanente de code, `main`, toujours livrable. Pas de branche `dev`. Seule exception : la branche `to-do` de ce dépôt (ci-dessous).

## Branche `to-do` (travail restant)

Tout le travail non fait de l'écosystème est consigné dans [`TODO.md`](https://github.com/SforSkill/Project-s-docs/blob/to-do/TODO.md), sur la branche permanente `to-do` de Project-s-docs. Il ne doit jamais rester seulement dans une conversation, un rapport final ou une description de PR.

- **En fin de chantier** : ajouter ce qui reste, avec la raison (bloqué, en attente de données, de décision ou de fusion), ce qui le débloque et la source (PR, fichier, registre).
- **Point terminé** : le retirer dans le même mouvement, avec le lien de la PR qui le livre.
- **Commits** : directs sur `to-do` (`docs(todo): …`). Jamais de PR vers `main` ni de fusion dans `main`. Pour suivre les docs : `git merge origin/main` dans `to-do`.
- **Contenu** : le dépôt est public, donc ni secret ni extrait de dépôt privé.

## Protection de `main` (ruleset GitHub)

- Aucun push direct, aucune suppression, aucun force push.
- PR obligatoire avec 1 approbation ; les admins de l'org peuvent passer outre, dans une PR seulement.
- Checks requis : `rust / lint`, `rust / test`, `rust / boundaries`, `rust / deny` (workflow commun [`rust.yml`](../.github/workflows/rust.yml)), `pr-title` (titre Conventional Commits), et les jobs propres au dépôt (ex. `image` pour Project-s-server).
- Fusion en **squash** uniquement, branche supprimée après fusion.

## Cycle

1. `git switch main && git pull && git switch -c fix/probleme` (préfixes `feat/`, `fix/`, `docs/`, `chore/`, `ci/`, `refactor/`, `perf/`, `test/`).
2. PR vers `main`, titre au format [Conventional Commits](https://www.conventionalcommits.org/fr/) : `fix(server): …`, `feat(client): …`. Le squash fait du titre le commit lu par release-please.
3. Revue, CI verte, fusion.
4. release-please ouvre ou met à jour la PR `chore(main): release x.y.z` : elle cumule tout ce qui a été fusionné depuis la dernière version (changelog, `version.txt`, `Cargo.toml`, `Cargo.lock`).
5. Fusionner cette PR quand on veut publier : tag `vx.y.z`, release GitHub, puis `release.yml` y attache les archives Windows et Linux.

Types qui déclenchent une version : `feat` (mineure), `fix` et `perf` (patch), `!` ou `BREAKING CHANGE:` (majeure). `docs`, `chore`, `ci`, `test`, `refactor`, `style`, `build` n'en déclenchent pas.

Versions alpha (`versioning: prerelease`, `prerelease-type: alpha`) : le suffixe `-alpha.N` signale déjà une version instable, donc la release GitHub n'est pas cochée « pre-release » (une pre-release ne peut pas être « Latest » et n'apparaît pas dans le bloc Releases du dépôt). Pour passer en stable, fusionner une PR dont le corps du commit contient `Release-As: 0.1.0`.

Corriger une ancienne version : créer alors une branche `release/0.x` depuis son tag et y recopier le correctif (cherry-pick). Pas avant d'en avoir besoin.

## GitHub App de release

release-please utilise une GitHub App de l'org plutôt que `GITHUB_TOKEN`, sinon sa PR et son tag ne déclenchent aucun workflow (CI jamais lancée, archives jamais construites).

- Permissions du repo : Contents et Pull requests en lecture/écriture, Metadata en lecture ; webhook désactivé ; installée sur ce repo seulement.
- Org : variable `RELEASE_APP_ID`, secret `RELEASE_APP_PRIVATE_KEY` (clé `.pem` de l'App).

## Identité

Commits au nom du noreply GitHub du compte (`<id>+<login>@users.noreply.github.com`), jamais d'adresse professionnelle ou d'école.
