"""Client HTTP partagé pour les exercices JSONPlaceholder."""
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2
REQUETES_HTTP = 0


class ErreurAPI(Exception):
    """Échec d'un appel à l'API après gestion des erreurs attendues."""


def appel_api(url, tentatives=3, methode="GET", **kwargs):
    """Réessaie les erreurs réseau, timeouts et 5xx; jamais les 4xx."""
    global REQUETES_HTTP
    if tentatives < 1:
        raise ValueError("tentatives doit être positif")
    kwargs.setdefault("timeout", TIMEOUT)
    for essai in range(tentatives):
        try:
            REQUETES_HTTP += 1
            reponse = requests.request(methode, url, **kwargs)
            if reponse.status_code >= 500:
                raise ErreurAPI(f"Erreur serveur {reponse.status_code}: {url}")
            reponse.raise_for_status()
            return reponse
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout, ErreurAPI) as exc:
            if essai == tentatives - 1:
                raise ErreurAPI(f"API indisponible après {tentatives} tentative(s): {exc}") from exc
            time.sleep(2 ** essai)  # 1 s, puis 2 s; 4 s si un quatrième essai est demandé.
        except requests.exceptions.HTTPError as exc:
            raise ErreurAPI(f"Erreur HTTP {reponse.status_code}: {url}") from exc


def get_user(user_id):
    """Renvoie un utilisateur, ou None si son ID est absent."""
    try:
        return appel_api(f"{BASE_URL}/users/{user_id}").json()
    except ErreurAPI as exc:
        if "Erreur HTTP 404" in str(exc):
            print(f"Utilisateur {user_id} introuvable (404).")
            return None
        raise
