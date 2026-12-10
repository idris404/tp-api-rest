"""Exercice 4 : les écritures sont simulées par JSONPlaceholder."""
from api import BASE_URL, ErreurAPI, appel_api

ENTETES = {"Content-Type": "application/json; charset=UTF-8"}


def main():
    nouveau = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
    cree = appel_api(f"{BASE_URL}/posts", methode="POST", json=nouveau, headers=ENTETES)
    print("POST :", cree.status_code, "id =", cree.json().get("id"))
    print("201 indique qu'une ressource a été créée (simulée), contrairement à 200 pour une réponse ordinaire.")
    print("Content-Type envoyé :", cree.request.headers.get("Content-Type"))
    remplace = appel_api(f"{BASE_URL}/posts/1", methode="PUT", json={"title": "Titre remplacé"}, headers=ENTETES)
    modifie = appel_api(f"{BASE_URL}/posts/1", methode="PATCH", json={"title": "Titre corrigé"}, headers=ENTETES)
    print("PUT :", remplace.status_code, remplace.json())
    print("PATCH :", modifie.status_code, modifie.json())
    print("PUT remplace les champs fournis; body et userId absents de l'envoi ne sont plus présents dans la réponse.")
    print("PATCH ne modifie que title et conserve les autres champs dans la réponse.")
    supprime = appel_api(f"{BASE_URL}/posts/1", methode="DELETE", headers=ENTETES)
    print("DELETE :", supprime.status_code, repr(supprime.text))


if __name__ == "__main__":
    try:
        main()
    except (ErreurAPI, ValueError) as exc:
        print(f"Échec de l'exercice 4 : {exc}")
