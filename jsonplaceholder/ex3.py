"""Exercice 3 : jointures locales. Exactement 3 requêtes HTTP : /users, /posts, /comments."""
from collections import Counter
from api import BASE_URL, ErreurAPI, appel_api


def afficher_article(post_id, articles, utilisateurs, commentaires_par_article):
    article = articles[post_id]
    print(f"Titre   : {article['title']}")
    print(f"Auteur  : {utilisateurs[article['userId']]['name']}")
    print(f"Comment.: {commentaires_par_article[post_id]}")


def main():
    utilisateurs = {u["id"]: u for u in appel_api(f"{BASE_URL}/users").json()}
    articles = {p["id"]: p for p in appel_api(f"{BASE_URL}/posts").json()}
    commentaires = appel_api(f"{BASE_URL}/comments").json()
    commentaires_par_article = Counter(c["postId"] for c in commentaires)
    afficher_article(1, articles, utilisateurs, commentaires_par_article)
    totaux = Counter()
    for article in articles.values():
        totaux[article["userId"]] += commentaires_par_article[article["id"]]
    meilleur_id, total = max(totaux.items(), key=lambda element: element[1])
    print(f"Plus commenté : {utilisateurs[meilleur_id]['name']} ({total} commentaires)")
    ids_articles = {p["id"] for p in articles.values() if p["userId"] == 1}
    domaines = sorted({c["email"].rsplit("@", 1)[1].lower() for c in commentaires if c["postId"] in ids_articles})
    print("Domaines des commentaires de l'utilisateur 1 :", ", ".join(domaines))


if __name__ == "__main__":
    try:
        main()
    except (ErreurAPI, ValueError) as exc:
        print(f"Échec de l'exercice 3 : {exc}")
