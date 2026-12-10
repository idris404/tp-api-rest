"""Client CLI : lire, creer, modifier ou supprimer un article simulé."""
import argparse
import json
from api import BASE_URL, ErreurAPI, appel_api

ENTETES = {"Content-Type": "application/json; charset=UTF-8"}


def main():
    parser = argparse.ArgumentParser(description="Client JSONPlaceholder")
    commandes = parser.add_subparsers(dest="commande", required=True)
    lire = commandes.add_parser("lire")
    lire.add_argument("id", type=int)
    creer = commandes.add_parser("creer")
    creer.add_argument("titre")
    creer.add_argument("contenu")
    modifier = commandes.add_parser("modifier")
    modifier.add_argument("id", type=int)
    modifier.add_argument("titre")
    supprimer = commandes.add_parser("supprimer")
    supprimer.add_argument("id", type=int)
    args = parser.parse_args()
    if args.commande == "lire":
        reponse = appel_api(f"{BASE_URL}/posts/{args.id}")
    elif args.commande == "creer":
        reponse = appel_api(f"{BASE_URL}/posts", methode="POST", json={"title": args.titre, "body": args.contenu, "userId": 1}, headers=ENTETES)
    elif args.commande == "modifier":
        reponse = appel_api(f"{BASE_URL}/posts/{args.id}", methode="PATCH", json={"title": args.titre}, headers=ENTETES)
    else:
        reponse = appel_api(f"{BASE_URL}/posts/{args.id}", methode="DELETE", headers=ENTETES)
    print("Code HTTP :", reponse.status_code)
    print("Content-Type envoyé :", reponse.request.headers.get("Content-Type", "non requis pour GET"))
    print(json.dumps(reponse.json(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ErreurAPI, ValueError) as exc:
        print(f"Erreur : {exc}")
        raise SystemExit(1)
