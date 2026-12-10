"""Exercice 1 : première requête, JSON et liste des utilisateurs."""
from api import BASE_URL, ErreurAPI, appel_api, get_user


def main():
    utilisateur = get_user(1)
    print("Type de response.json() :", type(utilisateur).__name__)  # dict
    print(f"Nom : {utilisateur['name']} | E-mail : {utilisateur['email']} | Ville : {utilisateur['address']['city']}")
    for personne in appel_api(f"{BASE_URL}/users").json():
        print(f"[{personne['id']}] {personne['name']} - {personne['company']['name']}")


if __name__ == "__main__":
    try:
        main()
    except (ErreurAPI, ValueError) as exc:
        print(f"Échec de l'exercice 1 : {exc}")
