"""Application de scolarité de l'UIN — étape 6 : notes par module et contrôle des
inscriptions."""

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7
LARGEUR = 62
COEFFICIENTS = {
    "Programmation Python": 4,
    "SGBDR Oracle": 3,
    "Recherche opérationnelle": 3,
}

type Inscription = tuple[str, str]
type Fiches = dict[str, dict[str, str]]
type Notes = dict[str, dict[str, float]]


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


def calculer_moyenne_generale(notes_etudiant: dict[str, float]) -> float:
    """Renvoie la moyenne des modules notés, pondérée par leurs coefficients."""
    points = sum(note * COEFFICIENTS[module] for module, note in notes_etudiant.items())
    total_coefficients = sum(COEFFICIENTS[module] for module in notes_etudiant)
    return points / total_coefficients


def classer(notes: Notes) -> list[tuple[str, float]]:
    """Renvoie les couples (matricule, moyenne générale), du meilleur au plus faible."""
    moyennes = {
        matricule: calculer_moyenne_generale(notes_etudiant)
        for matricule, notes_etudiant in notes.items()
    }
    return sorted(moyennes.items(), key=lambda couple: couple[1], reverse=True)


def regrouper_par_filiere(etudiants: Fiches) -> dict[str, list[str]]:
    """Renvoie, pour chaque filière, la liste triée des noms de ses étudiants."""
    groupes: dict[str, list[str]] = {}
    for fiche in etudiants.values():
        filiere = fiche["filiere"]
        if filiere not in groupes:
            groupes[filiere] = []
        groupes[filiere].append(fiche["nom"])
    return {filiere: sorted(noms) for filiere, noms in groupes.items()}


def trouver_doublons(inscriptions: list[Inscription]) -> set[Inscription]:
    """Renvoie les inscriptions qui figurent plus d'une fois dans la liste."""
    deja_vues: set[Inscription] = set()
    doublons: set[Inscription] = set()
    for inscription in inscriptions:
        if inscription in deja_vues:
            doublons.add(inscription)
        deja_vues.add(inscription)
    return doublons


def trouver_notes_manquantes(
    inscriptions: list[Inscription], notes: Notes
) -> set[Inscription]:
    """Renvoie les inscriptions pour lesquelles aucune note n'est enregistrée."""
    notees = {
        (matricule, module)
        for matricule, notes_etudiant in notes.items()
        for module in notes_etudiant
    }
    return set(inscriptions) - notees


def creer_etudiants_exemple() -> Fiches:
    """Renvoie les fiches de quelques étudiants."""
    return {
        "UIN-2024-0137": {"nom": "Adam Moussa Salima", "filiere": "Informatique"},
        "UIN-2024-0092": {"nom": "Kader Seyni", "filiere": "Télécommunications"},
        "UIN-2024-0021": {"nom": "Sita Halidou Aïcha", "filiere": "Informatique"},
        "UIN-2024-0158": {"nom": "Yacouba Tanko", "filiere": "Informatique"},
        "UIN-2024-0075": {
            "nom": "Hama Maliki Rakiatou",
            "filiere": "Télécommunications",
        },
        "UIN-2023-0210": {"nom": "Abdoul Aziz Moussa", "filiere": "Informatique"},
    }


def creer_notes_exemple() -> Notes:
    """Renvoie des notes fictives ; un étudiant n'a pas été noté dans un module."""
    return {
        "UIN-2024-0137": {
            "Programmation Python": 13.5,
            "SGBDR Oracle": 12.0,
            "Recherche opérationnelle": 14.5,
        },
        "UIN-2024-0092": {
            "Programmation Python": 9.3,
            "SGBDR Oracle": 11.0,
            "Recherche opérationnelle": 8.5,
        },
        "UIN-2024-0021": {
            "Programmation Python": 18.5,
            "SGBDR Oracle": 16.0,
            "Recherche opérationnelle": 17.5,
        },
        "UIN-2024-0158": {"Programmation Python": 6.4, "SGBDR Oracle": 7.5},
        "UIN-2024-0075": {
            "Programmation Python": 11.2,
            "SGBDR Oracle": 13.0,
            "Recherche opérationnelle": 10.5,
        },
        "UIN-2023-0210": {
            "Programmation Python": 15.8,
            "SGBDR Oracle": 14.0,
            "Recherche opérationnelle": 12.5,
        },
    }


def creer_inscriptions_exemple(etudiants: Fiches) -> list[Inscription]:
    """Inscrit chaque étudiant à chaque module, avec une inscription saisie deux fois."""
    inscriptions = [
        (matricule, module) for matricule in etudiants for module in COEFFICIENTS
    ]
    inscriptions.append(("UIN-2024-0092", "SGBDR Oracle"))
    return inscriptions


def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print("Gestion des inscriptions et des résultats")
    print(UNIVERSITE)
    print(f"Année universitaire {ANNEE}")
    print("=" * LARGEUR)


def afficher_releve(matricule: str, etudiants: Fiches, notes: Notes) -> None:
    """Affiche le relevé de notes de l'étudiant portant ce matricule."""
    fiche = etudiants[matricule]
    notes_etudiant = notes.get(matricule, {})

    print()
    print(f"Étudiant : {fiche['nom']}")
    print(f"Matricule : {matricule}")
    print(f"Filière   : {fiche['filiere']}")
    print("-" * LARGEUR)
    print(f"{'Module':<30}{'Coef.':>6}{'Note':>8} Décision")
    for module, coefficient in COEFFICIENTS.items():
        if module in notes_etudiant:
            note = notes_etudiant[module]
            print(
                f"{module:<30}{coefficient:>6}{note:>8.2f} {determiner_decision(note)}"
            )
        else:
            print(f"{module:<30}{coefficient:>6}{'-':>8} Non noté")
    print("-" * LARGEUR)

    if notes_etudiant:
        moyenne = calculer_moyenne_generale(notes_etudiant)
        print(f"{'Moyenne générale':<36}{moyenne:>8.2f} {determiner_mention(moyenne)}")


def afficher_classement(etudiants: Fiches, notes: Notes) -> None:
    """Affiche le classement général de la promotion."""
    print()
    print(f"{'Rang':<6}{'Nom':<24}{'Moyenne':>8} {'Mention':<12}Décision")
    print("-" * LARGEUR)
    for rang, (matricule, moyenne) in enumerate(classer(notes), start=1):
        nom = etudiants[matricule]["nom"]
        mention = determiner_mention(moyenne)
        decision = determiner_decision(moyenne)
        print(f"{rang:<6}{nom:<24}{moyenne:>8.2f} {mention:<12}{decision}")


def afficher_filieres(etudiants: Fiches) -> None:
    """Affiche les étudiants de chaque filière."""
    print()
    for filiere, noms in regrouper_par_filiere(etudiants).items():
        print(f"{filiere} ({len(noms)})")
        for nom in noms:
            print(f"  {nom}")


def afficher_controle(
    inscriptions: list[Inscription], etudiants: Fiches, notes: Notes
) -> None:
    """Signale les inscriptions en double et celles qui n'ont pas de note."""
    print()
    print(f"Inscriptions saisies    : {len(inscriptions)}")
    print(f"Inscriptions distinctes : {len(set(inscriptions))}")

    print("Inscriptions en double :")
    for matricule, module in sorted(trouver_doublons(inscriptions)):
        print(f"  {etudiants[matricule]['nom']} - {module}")

    print("Inscriptions sans note :")
    for matricule, module in sorted(trouver_notes_manquantes(inscriptions, notes)):
        print(f"  {etudiants[matricule]['nom']} - {module}")


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    etudiants = creer_etudiants_exemple()
    notes = creer_notes_exemple()
    inscriptions = creer_inscriptions_exemple(etudiants)
    afficher_entete()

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
                    print(f"Aucun étudiant ne porte le matricule {matricule}.")
            case "2":
                afficher_classement(etudiants, notes)
            case "3":
                afficher_filieres(etudiants)
            case "4":
                afficher_controle(inscriptions, etudiants, notes)
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez un chiffre de 0 à 4.")


if __name__ == "__main__":
    main()