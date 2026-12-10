"""Exercice 6 : rapport d'activité. Cinq routes globales, cinq appels si aucun retry."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import api

CHAMPS = ["id", "nom", "ville", "articles", "commentaires_recus", "taches", "taux_termine", "albums"]


def construire_rapport():
    # Une requête par route : /users, /posts, /comments, /todos, /albums = 5.
    utilisateurs = api.appel_api(f"{api.BASE_URL}/users").json()
    articles = api.appel_api(f"{api.BASE_URL}/posts").json()
    commentaires = api.appel_api(f"{api.BASE_URL}/comments").json()
    taches = api.appel_api(f"{api.BASE_URL}/todos").json()
    albums = api.appel_api(f"{api.BASE_URL}/albums").json()
    articles_par_utilisateur = Counter(a["userId"] for a in articles)
    auteur_par_article = {a["id"]: a["userId"] for a in articles}
    recus = Counter(auteur_par_article[c["postId"]] for c in commentaires if c["postId"] in auteur_par_article)
    taches_par_utilisateur = Counter(t["userId"] for t in taches)
    terminees = Counter(t["userId"] for t in taches if t["completed"])
    albums_par_utilisateur = Counter(a["userId"] for a in albums)
    lignes = []
    for u in utilisateurs:
        identifiant = u["id"]
        nombre_taches = taches_par_utilisateur[identifiant]
        lignes.append({
            "id": identifiant, "nom": u["name"], "ville": u["address"]["city"],
            "articles": articles_par_utilisateur[identifiant],
            "commentaires_recus": recus[identifiant], "taches": nombre_taches,
            "taux_termine": round(100 * terminees[identifiant] / nombre_taches, 1) if nombre_taches else 0.0,
            "albums": albums_par_utilisateur[identifiant],
        })
    return sorted(lignes, key=lambda ligne: (-ligne["commentaires_recus"], ligne["id"]))


def main():
    parser = argparse.ArgumentParser(description="Rapport d'activité JSONPlaceholder")
    parser.add_argument("--user", type=int, help="ID de l'utilisateur à conserver")
    parser.add_argument("--format", choices=["csv", "json"], help="Un seul format (par défaut : les deux)")
    args = parser.parse_args()
    lignes = construire_rapport()
    if args.user is not None:
        lignes = [ligne for ligne in lignes if ligne["id"] == args.user]
        if not lignes:
            parser.error(f"Utilisateur {args.user} absent de l'API")
    dossier = Path(__file__).resolve().parent
    if args.format in (None, "csv"):
        with (dossier / "rapport.csv").open("w", encoding="utf-8", newline="") as fichier:
            writer = csv.DictWriter(fichier, fieldnames=CHAMPS)
            writer.writeheader()
            writer.writerows(lignes)
        print("Écrit :", dossier / "rapport.csv")
    if args.format in (None, "json"):
        with (dossier / "rapport.json").open("w", encoding="utf-8") as fichier:
            json.dump(lignes, fichier, ensure_ascii=False, indent=2)
            fichier.write("\n")
        print("Écrit :", dossier / "rapport.json")
    # « Actif » = somme des articles, commentaires reçus, tâches et albums.
    plus_actif = max(lignes, key=lambda u: u["articles"] + u["commentaires_recus"] + u["taches"] + u["albums"])
    moyenne = sum(u["taux_termine"] for u in lignes) / len(lignes)
    print(f"Plus actif : {plus_actif['nom']} ; taux moyen : {moyenne:.1f} % ; requêtes HTTP : {api.REQUETES_HTTP}")


if __name__ == "__main__":
    try:
        main()
    except (api.ErreurAPI, ValueError, OSError) as exc:
        print(f"Rapport non généré : {exc}")
        raise SystemExit(1)
