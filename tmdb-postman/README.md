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

## Publier la documentation Postman

Dans Postman, ouvrir la collection, choisir **View documentation**, vérifier les descriptions et sélectionner **Publish**. La collection exportée est prête à être importée ; une URL publique Postman ne peut être obtenue qu'après publication depuis un compte Postman. Vérifier l'URL en navigation privée et l'ajouter ci-dessous :

URL de documentation publique : à renseigner après publication.

Les résultats TMDB changent avec le temps. La collection contient donc des tests et des calculs reproductibles, sans captures de données présentées comme des résultats actuels.

Référence : [Documentation officielle TMDB](https://developer.themoviedb.org/docs/getting-started).
