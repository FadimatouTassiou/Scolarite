"""Application de scolarité de l'UIN — étape 4 : découpage en fonctions."""

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
NOTE_MIN = 0
NOTE_MAX = 20
SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7
LARGEUR = 44


def calculer_moyenne(note_cc: float, note_projet: float, note_examen: float) -> float:
    """Renvoie la moyenne pondérée d'un module."""
    return note_cc * POIDS_CC + note_projet * POIDS_PROJET + note_examen * POIDS_EXAMEN


def determiner_mention(moyenne: float) -> str:
    """Renvoie la mention correspondant à une moyenne sur 20."""
    if moyenne >= 18:
        return "Excellent"
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"


def determiner_decision(moyenne: float) -> str:
    """Renvoie la décision du jury : Validé, Rattrapage ou Ajourné."""
    if moyenne >= SEUIL_VALIDATION:
        return "Validé"
    if moyenne >= SEUIL_RATTRAPAGE:
        return "Rattrapage"
    return "Ajourné"


def saisir_note(libelle: str) -> float:
    """Demande une note comprise entre NOTE_MIN et NOTE_MAX et la renvoie."""
    while True:
        note = float(input(f"{libelle} : "))
        if NOTE_MIN <= note <= NOTE_MAX:
            return note
        print(f"La note doit être comprise entre {NOTE_MIN} et {NOTE_MAX}.")


def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print("Gestion des inscriptions et des résultats")
    print(UNIVERSITE)
    print(f"Année universitaire {ANNEE}")
    print("=" * LARGEUR)


def afficher_releve(
    nom: str,
    matricule: str,
    module: str,
    note_cc: float,
    note_projet: float,
    note_examen: float,
) -> None:
    """Affiche le relevé d'un étudiant pour un module."""
    moyenne = calculer_moyenne(note_cc, note_projet, note_examen)
    print()
    print("-" * LARGEUR)
    print(f"Étudiant : {nom}")
    print(f"Matricule : {matricule}")
    print(f"Module : {module}")
    print("-" * LARGEUR)
    print(f"{'Contrôle continu':<20}{POIDS_CC:>6.0%}{note_cc:>10.2f}")
    print(f"{'Projet':<20}{POIDS_PROJET:>6.0%}{note_projet:>10.2f}")
    print(f"{'Examen final':<20}{POIDS_EXAMEN:>6.0%}{note_examen:>10.2f}")
    print("-" * LARGEUR)
    print(f"{'Moyenne du module':<26}{moyenne:>10.2f} / 20")
    print(f"{'Mention':<26}{determiner_mention(moyenne):>10}")
    print(f"{'Décision':<26}{determiner_decision(moyenne):>10}")
    print("=" * LARGEUR)


def afficher_bareme() -> None:
    """Affiche le barème des mentions."""
    print()
    print("Barème des mentions")
    print("  18 et plus : Excellent")
    print("  de 16 à 18 : Très bien")
    print("  de 14 à 16 : Bien")
    print("  de 12 à 14 : Assez bien")
    print("  de 10 à 12 : Passable")
    print("  moins de 10 : Insuffisant")


def traiter_etudiant() -> None:
    """Saisit l'identité et les notes d'un étudiant, puis affiche son relevé."""
    nom = input("Nom et prénom de l'étudiant : ").strip().title()
    matricule = input("Matricule : ").strip().upper()
    module = input("Module : ").strip()
    note_cc = saisir_note("Note de contrôle continu")
    note_projet = saisir_note("Note de projet")
    note_examen = saisir_note("Note d'examen")
    afficher_releve(nom, matricule, module, note_cc, note_projet, note_examen)


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    afficher_entete()
    while True:
        print()
        print("1. Saisir les notes d'un étudiant")
        print("2. Afficher le barème des mentions")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        match choix:
            case "1":
                traiter_etudiant()
            case "2":
                afficher_bareme()
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez 1, 2 ou 0.")


if __name__ == "__main__":
    main()