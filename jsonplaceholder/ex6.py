"""Exercice 6 : point d'entrée demandé ; délègue au mini-projet rapport.py."""
from rapport import main
from api import ErreurAPI

if __name__ == "__main__":
    try:
        main()
    except (ErreurAPI, ValueError, OSError) as exc:
        print(f"Rapport non généré : {exc}")
        raise SystemExit(1)
