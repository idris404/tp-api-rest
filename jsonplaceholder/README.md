# TP Python : JSONPlaceholder

Prérequis : Python 3.10+ et `pip install -r requirements.txt`.

Chaque exercice se lance depuis ce dossier avec `python exN.py` (N de 1 à 6). L’exercice 6 est aussi disponible avec `python rapport.py`. Le client demandé à l'exercice 4 est `blog.py` : `python blog.py lire 5`, `python blog.py creer "Titre" "Contenu"`, `python blog.py modifier 5 "Nouveau titre"` ou `python blog.py supprimer 5`.

`rapport.py` crée `rapport.csv` et `rapport.json`. Options : `--user 3` et `--format csv|json`. Sans nouvel essai, il utilise cinq appels HTTP, un par route. Le compteur affiche les vrais appels, y compris d'éventuelles reprises. Les écritures de l'exercice 4 sont simulées par JSONPlaceholder.

## Exercice 5 : réactions aux erreurs

| Situation | Exception ou code | Réaction du script |
| --- | --- | --- |
| Ressource introuvable | 404 / `HTTPError` | Message clair et `None` pour `get_user`; aucun nouvel essai |
| Serveur injoignable | `ConnectionError` | Jusqu'à 3 tentatives puis message d'échec |
| Réponse trop lente | `Timeout` | Délai de 2 s, jusqu'à 3 tentatives puis message d'échec |
| Erreur serveur | 5xx | Jusqu'à 3 tentatives puis message d'échec |

Les attentes avant les nouvelles tentatives sont de 1 et 2 secondes pour trois essais. Une quatrième tentative demanderait aussi 4 secondes d'attente. La mesure de temps de l'exercice 2 dépend du réseau au moment de l'exécution.
