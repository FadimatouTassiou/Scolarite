"""Choix du moyen de stockage d'après un nom : csv, sqlite ou postgres."""

import os
from pathlib import Path

from scolarite.bases import StockagePostgres, StockageSQLite
from scolarite.erreurs import StockageError
from scolarite.fichiers import StockageCSV
from scolarite.stockage import Stockage

DOSSIER_DONNEES = Path("donnees")
FICHIER_SQLITE = DOSSIER_DONNEES / "scolarite.db"
VARIABLE_ADRESSE = "SCOLARITE_POSTGRES"


def creer_stockage(nom: str) -> Stockage:
    """Renvoie le stockage correspondant au nom, ou lève StockageError."""
    match nom.strip().lower():
        case "csv":
            return StockageCSV(DOSSIER_DONNEES)
        case "sqlite":
            return StockageSQLite(FICHIER_SQLITE)
        case "postgres":
            adresse = os.environ.get(VARIABLE_ADRESSE)
            if adresse is None:
                raise StockageError(
                    f"La variable d'environnement {VARIABLE_ADRESSE} n'est pas définie."
                )
            return StockagePostgres(adresse)
        case _:
            raise StockageError(
                f"Stockage inconnu : {nom} (choix possibles : csv, sqlite, postgres)."
            )
