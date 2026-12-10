# TP Postman : TMDB

Importer `TMDB.postman_collection.json` dans Postman. Dans votre compte [TMDB](https://www.themoviedb.org/settings/api), récupérer le **API Read Access Token**, puis renseigner `tmdb_read_token` dans un environnement Postman privé. Ne jamais exporter le jeton rempli vers GitHub. Les requêtes utilisent `Authorization: Bearer {{tmdb_read_token}}`.

## Ordre des exercices

1. Rechercher un film. Le premier ID TMDB trouvé est mémorisé dans `movie_id`.
2. Essayer les filtres `primary_release_year`, `vote_average.gte` et `vote_count.gte` sur `/discover/movie`.
3. Voir le détail du film avec `append_to_response=credits` pour inclure les acteurs.
4. Rechercher une personne, puis consulter `/person/{person_id}/movie_credits`.
5. Exécuter les deux requêtes « Films populaires » dans l'ordre. La console Postman affiche les 30 premiers films du classement des deux pages.
6. Exécuter le dossier « Exercice 6 » avec le **Collection Runner**. La console affiche les ID comparés puis les trois meilleures notes. `film_limit` vaut 10 par défaut : il s'agit des dix films les plus populaires de la filmographie, pas de l'ensemble des films de l'acteur. Les notes sont `vote_average` de TMDB et non des notes IMDb.

La collection est documentée avec une description pour chaque dossier et chaque requête, et inclut des tests Postman. Le sujet utilise parfois « ID IMDb » alors que les routes de détail et de filmographie demandent un **ID TMDB**. Le détail du film contient aussi `imdb_id` si l'on souhaite observer cet identifiant.

## Documentation Postman publiée

La collection a été importée dans Postman et sa documentation a été publiée le 10 décembre 2026 : [ouvrir la documentation publique](https://documenter.getpostman.com/view/41684500/2sBYPy1WPc). La page publique affiche les sept dossiers et leurs requêtes. Aucun environnement ni jeton TMDB n’a été publié. Pour vérifier les réponses réelles, renseigner `tmdb_read_token` dans un environnement privé et exécuter la collection.

## Résultats vérifiés le 10 décembre 2026

La collection complète a été exécutée dans le Collection Runner avec l’agent local Postman : **22 tests réussis, 0 erreur**. Les sept premiers appels et les appels de comparaison ont tous répondu HTTP 200. L’exercice 5 a réuni **30 films** à partir des deux premières pages de `/movie/popular` ; le classement détaillé apparaît dans la console Postman.

Pour l’exercice 6, l’acteur recherché était **Leonardo DiCaprio** (ID TMDB `6193`). Après sélection des dix films les plus populaires de sa filmographie et consultation de leurs fiches, les trois meilleures notes TMDB étaient :

| Rang | Film | ID TMDB | Note TMDB |
| ---: | --- | ---: | ---: |
| 1 | Inception | 27205 | 8,373 |
| 2 | Django Unchained | 68718 | 8,194 |
| 3 | Shutter Island | 11324 | 8,194 |

Les deux derniers films ont la même note ; la popularité TMDB les départage dans le script. Les résultats TMDB évoluent : relancer la collection pour obtenir un classement à jour. Le jeton utilisé pour cette vérification reste dans l’environnement privé et le coffre local Postman ; il n’est pas inclus dans le dépôt ni dans la documentation publique.

Référence : [Documentation officielle TMDB](https://developer.themoviedb.org/docs/getting-started).
