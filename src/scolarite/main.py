"""Point d'entrée de l'application de scolarité : le menu principal."""

import sys
from pathlib import Path

from scolarite.affichage import (
    afficher_bilan,
    afficher_classement,
    afficher_controle,
    afficher_entete,
    afficher_filieres,
    afficher_releve,
)
from scolarite.erreurs import ScolariteError
from scolarite.fichiers import StockageCSV, exporter_releve
from scolarite.registre import Registre
from scolarite.saisie import saisir_reel
from scolarite.stockage import Stockage

DOSSIER_DONNEES = Path("donnees")
DOSSIER_SORTIES = Path("sorties")


def saisir_et_enregistrer_note(registre: Registre, stockage: Stockage) -> None:
    """Demande un matricule, un module et une note, puis enregistre la note."""
    etudiant = registre.chercher_etudiant(input("Matricule : ").strip().upper())
    nom_module = input("Module : ").strip()
    note = saisir_reel("Note : ")
    registre.enregistrer_note(etudiant.matricule, nom_module, note)
    stockage.enregistrer_notes(registre)
    print(f"Note enregistrée : {note:.2f} en {nom_module} pour {etudiant.nom}.")


def main() -> None:
    """Charge les données, affiche le menu et exécute les choix de l'utilisateur."""
    stockage = StockageCSV(DOSSIER_DONNEES)
    try:
        registre, anomalies = stockage.charger()
    except FileNotFoundError as erreur:
        print(f"Fichier de données introuvable : {erreur.filename}")
        print("Lancez l'application depuis le dossier du projet.")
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
        print("3. Étudiants par filière")
        print("4. Contrôle des inscriptions")
        print("5. Enregistrer une note")
        print("6. Exporter un relevé en JSON")
        print("7. Bilan financier et décisions")
        print("0. Quitter")

        try:
            choix = input("Votre choix : ").strip()
            match choix:
                case "1":
                    matricule = input("Matricule : ").strip().upper()
                    afficher_releve(registre.chercher_etudiant(matricule))
                case "2":
                    afficher_classement(registre)
                case "3":
                    afficher_filieres(registre)
                case "4":
                    afficher_controle(registre)
                case "5":
                    saisir_et_enregistrer_note(registre, stockage)
                case "6":
                    matricule = input("Matricule : ").strip().upper()
                    etudiant = registre.chercher_etudiant(matricule)
                    chemin = exporter_releve(DOSSIER_SORTIES, etudiant)
                    print(f"Relevé écrit dans {chemin}")
                case "7":
                    afficher_bilan(registre)
                case "0":
                    print("Fin du programme. Jazakoumoullahou Khayran !")
                    break
                case _:
                    print("Choix invalide : tapez un chiffre de 0 à 7.")
        except ScolariteError as erreur:
            print(f"Opération refusée : {erreur}")
        except KeyboardInterrupt:
            print()
            print("Programme interrompu au clavier.")
            break


if __name__ == "__main__":
    main()
