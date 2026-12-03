"""Copie des données de la scolarité d'un moyen de stockage vers un autre."""

import sys

from scolarite.erreurs import StockageError
from scolarite.fabrique import creer_stockage


def main() -> None:
    """Lit les données dans le stockage source et les écrit dans la destination."""
    if len(sys.argv) != 3:
        print("Usage : uv run scolarite-importer SOURCE DESTINATION")
        print("  où SOURCE et DESTINATION valent csv, sqlite ou postgres")
        sys.exit(2)

    try:
        registre, anomalies = creer_stockage(sys.argv[1]).charger()
        creer_stockage(sys.argv[2]).enregistrer_tout(registre)
    except StockageError as erreur:
        print(f"Importation impossible : {erreur}")
        sys.exit(1)

    inscriptions = sum(len(e.inscriptions) for e in registre.etudiants)
    print(
        f"{len(registre.modules)} modules, {len(registre)} étudiants "
        f"et {inscriptions} inscriptions copiés."
    )
    for anomalie in anomalies:
        print(f"  ligne ignorée : {anomalie}")


if __name__ == "__main__":
    main()
