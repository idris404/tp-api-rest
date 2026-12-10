"""Exercice 2 : filtres, regroupement, mesure et pagination."""
from collections import defaultdict
from time import perf_counter
from api import BASE_URL, ErreurAPI, appel_api


def taux(taches):
    return 100 * sum(t["completed"] for t in taches) / len(taches) if taches else 0.0


def main():
    utilisateurs = appel_api(f"{BASE_URL}/users").json()
    reponse = appel_api(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
    print("URL filtrée :", reponse.url)
    taches_5 = appel_api(f"{BASE_URL}/todos", params={"userId": 5}).json()
    terminees = sum(t["completed"] for t in taches_5)
    print(f"Utilisateur 5 : {terminees} terminées, {len(taches_5) - terminees} non terminées")

    debut = perf_counter()
    par_requete = {u["id"]: taux(appel_api(f"{BASE_URL}/todos", params={"userId": u["id"]}).json()) for u in utilisateurs}
    duree_a = perf_counter() - debut
    debut = perf_counter()
    toutes = appel_api(f"{BASE_URL}/todos").json()
    groupes = defaultdict(list)
    for tache in toutes:
        groupes[tache["userId"]].append(tache)
    par_regroupement = {u["id"]: taux(groupes[u["id"]]) for u in utilisateurs}
    duree_b = perf_counter() - debut
    for u in utilisateurs:
        identifiant = u["id"]
        assert par_requete[identifiant] == par_regroupement[identifiant]
        print(f"[{identifiant}] {u['name']} : {par_requete[identifiant]:.1f} %")
    print(f"Méthode a (une requête par utilisateur) : {duree_a:.3f} s ; méthode b (une requête globale) : {duree_b:.3f} s.")
    print("La méthode a paie plusieurs allers-retours réseau et transfère moins de données par appel.")
    print("La méthode b évite ces allers-retours, mais sa vitesse dépend aussi de la charge du serveur et du réseau.")
    articles = appel_api(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2}).json()
    print("Articles page 2 :", [(a["id"], a["title"]) for a in articles])


if __name__ == "__main__":
    try:
        main()
    except (ErreurAPI, ValueError) as exc:
        print(f"Échec de l'exercice 2 : {exc}")
