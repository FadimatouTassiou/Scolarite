"""Point d'entrée de l'application de scolarité : le menu principal."""

import os
import sys
from pathlib import Path

from scolarite.affichage import (
    afficher_bilan,
    afficher_classement,
    afficher_entete,
    afficher_filieres,
    afficher_releve,
)
from scolarite.erreurs import ScolariteError, StockageError
from scolarite.fabrique import creer_stockage
from scolarite.fichiers import exporter_releve
from scolarite.registre import Registre
from scolarite.saisie import saisir_reel
from scolarite.statistiques import (
    calculer_statistiques_filieres,
    calculer_statistiques_modules,
    generer_graphique_filieres,
    generer_graphique_moyennes_modules,
    registre_vers_dataframe,
)
from scolarite.stockage import Stockage

DOSSIER_SORTIES = Path("sorties")
VARIABLE_STOCKAGE = "SCOLARITE_STOCKAGE"


def saisir_et_enregistrer_note(registre: Registre, stockage: Stockage) -> None:
    """Demande un matricule, un module et une note, puis enregistre la note."""
    etudiant = registre.chercher_etudiant(input("Matricule : ").strip().upper())
    nom_module = input("Module : ").strip()
    note = saisir_reel("Note : ")
    registre.enregistrer_note(etudiant.matricule, nom_module, note)
    stockage.enregistrer_note(registre, etudiant.matricule, nom_module)
    print(f"Note enregistrée : {note:.2f} en {nom_module} pour {etudiant.nom}.")


def main() -> None:
    """Charge les données, affiche le menu et exécute les choix de l'utilisateur."""
    try:
        stockage = creer_stockage(os.environ.get(VARIABLE_STOCKAGE, "csv"))
        registre, anomalies = stockage.charger()
    except StockageError as erreur:
        print(f"Démarrage impossible : {erreur}")
        sys.exit(1)

    afficher_entete()
    print(f"{len(registre)} étudiants et {len(registre.modules)} modules chargés.")
    if anomalies:
        print(f"{len(anomalies)} ligne(s) ignorée(s) :")
        for anomalie in anomalies:
            print(f"  {anomalie}")

    while True:
        print()
        print("1. Relevé de notes d'un étudiant")
        print("2. Classement général")
        print("3. Répartition par filière")
        print("4. Bilan des résultats et des frais")
        print("5. Saisir une note")
        print("6. Exporter le relevé en JSON")
        print("7. Rapports et graphiques statistiques")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        try:
            match choix:
                case "1":
                    etudiant = registre.chercher_etudiant(
                        input("Matricule : ").strip().upper()
                    )
                    afficher_releve(etudiant)
                case "2":
                    afficher_classement(registre)
                case "3":
                    afficher_filieres(registre)
                case "4":
                    afficher_bilan(registre)
                case "5":
                    saisir_et_enregistrer_note(registre, stockage)
                case "6":
                    etudiant = registre.chercher_etudiant(
                        input("Matricule : ").strip().upper()
                    )
                    chemin = exporter_releve(DOSSIER_SORTIES, etudiant)
                    print(f"Relevé écrit dans {chemin}")
                case "7":
                    df = registre_vers_dataframe(registre)
                    print("\n=== Statistiques par module ===")
                    print(calculer_statistiques_modules(df))
                    print("\n=== Statistiques par filière ===")
                    print(calculer_statistiques_filieres(df))

                    generer_graphique_moyennes_modules(
                        df, DOSSIER_SORTIES / "moyennes_modules.png"
                    )
                    generer_graphique_filieres(
                        df, DOSSIER_SORTIES / "effectifs_filieres.png"
                    )
                    print(
                        f"\nGraphiques générés dans le dossier '{DOSSIER_SORTIES}/' !"
                    )
                case "0":
                    print("Fin du programme. Jazakoumoullahou Khayran !")
                    break
                case _:
                    print("Choix invalide : tapez un chiffre de 0 à 6.")
        except ScolariteError as erreur:
            print(f"Opération refusée : {erreur}")
        except KeyboardInterrupt:
            print("\nProgramme interrompu au clavier.")
            break


if __name__ == "__main__":
    main()
