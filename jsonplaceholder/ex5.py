"""Exercice 5 : ressources absentes, réseau et politique de reprise."""
import requests
from api import BASE_URL, ErreurAPI, TIMEOUT, appel_api, get_user


def main():
    reponse = requests.get(f"{BASE_URL}/users/999", timeout=TIMEOUT)
    print("/users/999 :", reponse.status_code, reponse.json())  # 404, {}
    print("get_user(999) :", get_user(999))
    try:
        requests.get("https://jsonplaceholder.invalid", timeout=TIMEOUT, proxies={"http": "", "https": ""})
    except requests.exceptions.ConnectionError:
        print("Panne réseau simulée : ConnectionError interceptée.")
    except requests.exceptions.Timeout:
        print("Adresse invalide : Timeout intercepté.")
    try:
        appel_api(f"{BASE_URL}/users/999")
    except ErreurAPI as exc:
        print("404 sans nouvelle tentative :", exc)
    print("Politique : timeout=2 s, jusqu'à 3 tentatives pour réseau/timeout/5xx, attente 1 puis 2 s.")


if __name__ == "__main__":
    try:
        main()
    except (ErreurAPI, ValueError) as exc:
        print(f"Échec de l'exercice 5 : {exc}")
