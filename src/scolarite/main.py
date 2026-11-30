"""Point d'entrée principal de l'application de scolarité (étape 8)."""

from scolarite.affichage import (
    afficher_classement,
    afficher_controle,
    afficher_entete,
    afficher_filieres,
    afficher_releve,
)
from scolarite.donnees import (
    Fiches,
    Notes,
    creer_etudiants_exemple,
    creer_inscriptions_exemple,
    creer_notes_exemple,
)
from scolarite.erreurs import ScolariteError
from scolarite.registre import chercher_etudiant, enregistrer_note
from scolarite.saisie import saisir_reel


def saisir_et_enregistrer_note(etudiants: Fiches, notes: Notes) -> None:
    """Demande un matricule, un module et une note au clavier puis l'enregistre."""
    matricule = input("Matricule : ").strip().upper()
    fiche = chercher_etudiant(etudiants, matricule)
    module = input("Module : ").strip()
    note = saisir_reel("Note : ")
    enregistrer_note(etudiants, notes, matricule, module, note)
    print(f"Note enregistrée : {note:.2f} en {module} pour {fiche['nom']}.")


def main() -> None:
    """Affiche le menu principal et capture les erreurs de l'application."""
    etudiants = creer_etudiants_exemple()
    notes = creer_notes_exemple()
    inscriptions = creer_inscriptions_exemple(etudiants)

    afficher_entete()
    print(f"{len(etudiants)} étudiants et {len(inscriptions)} inscriptions chargés.")

    while True:
        print()
        print("1. Relevé de notes d'un étudiant")
        print("2. Classement général")
        print("3. Étudiants par filière")
        print("4. Contrôle des inscriptions")
        print("5. Enregistrer une note")
        print("0. Quitter")

        try:
            choix = input("Votre choix : ").strip()
            match choix:
                case "1":
                    matricule = input("Matricule : ").strip().upper()
                    afficher_releve(matricule, etudiants, notes)
                case "2":
                    afficher_classement(etudiants, notes)
                case "3":
                    afficher_filieres(etudiants)
                case "4":
                    afficher_controle(etudiants, inscriptions, notes)
                case "5":
                    saisir_et_enregistrer_note(etudiants, notes)
                case "0":
                    print("Fin du programme. Jazakoumoullahou Khayran !")
                    break
                case _:
                    print("Choix invalide : tapez 1, 2, 3, 4, 5 ou 0.")
        except ScolariteError as erreur:
            print(f"Opération refusée : {erreur}")


if __name__ == "__main__":
    main()