"""Point d'entrée principal de l'application de scolarité (étape 7)."""

from scolarite.affichage import (
    afficher_classement,
    afficher_controle,
    afficher_entete,
    afficher_filieres,
    afficher_releve,
)
from scolarite.donnees import (
    creer_etudiants_exemple,
    creer_inscriptions_exemple,
    creer_notes_exemple,
)


def main() -> None:
    """Affiche le menu principal et traite les choix de l'utilisateur."""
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
        print("0. Quitter")

        choix = input("Votre choix : ").strip()
        match choix:
            case "1":
                matricule = input("Matricule : ").strip().upper()
                if matricule in etudiants:
                    afficher_releve(matricule, etudiants, notes)
                else:
                    print("Matricule inconnu.")
            case "2":
                afficher_classement(etudiants, notes)
            case "3":
                afficher_filieres(etudiants)
            case "4":
                afficher_controle(etudiants, inscriptions, notes)
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez 1, 2, 3, 4 ou 0.")


if __name__ == "__main__":
    main()