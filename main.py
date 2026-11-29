"""Application de scolarité de l'UIN — étape 5 : résultats d'une promotion."""

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
MODULE = "Programmation Python"
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
NOTE_MIN = 0
NOTE_MAX = 20
SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7
LARGEUR = 66

type Resultat = tuple[str, str, float]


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


def extraire_moyenne(resultat: Resultat) -> float:
    """Renvoie la moyenne contenue dans un résultat."""
    return resultat[2]


def classer(promotion: list[Resultat]) -> list[Resultat]:
    """Renvoie une nouvelle liste, triée de la meilleure moyenne à la plus faible."""
    return sorted(promotion, key=extraire_moyenne, reverse=True)


def calculer_moyenne_classe(promotion: list[Resultat]) -> float:
    """Renvoie la moyenne générale d'une promotion non vide."""
    total = 0.0
    for _, _, moyenne in promotion:
        total += moyenne
    return total / len(promotion)


def compter_decisions(promotion: list[Resultat]) -> tuple[int, int, int]:
    """Renvoie le nombre d'étudiants validés, en rattrapage et ajournés."""
    valides = 0
    rattrapages = 0
    ajournes = 0
    for _, _, moyenne in promotion:
        match determiner_decision(moyenne):
            case "Validé":
                valides += 1
            case "Rattrapage":
                rattrapages += 1
            case _:
                ajournes += 1
    return valides, rattrapages, ajournes


def creer_promotion_exemple() -> list[Resultat]:
    """Renvoie quelques résultats, pour essayer l'application sans tout saisir."""
    return [
        ("UIN-2024-0137", "Adam Moussa Salima", 13.5),
        ("UIN-2024-0092", "Kader Seyni", 9.3),
        ("UIN-2024-0021", "Sita Halidou Aïcha", 18.5),
        ("UIN-2024-0158", "Yacouba Tanko", 6.4),
        ("UIN-2024-0075", "Hama Maliki Rakiatou", 11.2),
        ("UIN-2023-0210", "Abdoul Aziz Moussa", 15.8),
    ]


def saisir_note(libelle: str) -> float:
    """Demande une note comprise entre NOTE_MIN et NOTE_MAX et la renvoie."""
    while True:
        note = float(input(f"{libelle} : "))
        if NOTE_MIN <= note <= NOTE_MAX:
            return note
        print(f"La note doit être comprise entre {NOTE_MIN} et {NOTE_MAX}.")


def saisir_resultat() -> Resultat:
    """Saisit l'identité et les notes d'un étudiant, et renvoie son résultat."""
    nom = input("Nom et prénom de l'étudiant : ").strip().title()
    matricule = input("Matricule : ").strip().upper()
    note_cc = saisir_note("Note de contrôle continu")
    note_projet = saisir_note("Note de projet")
    note_examen = saisir_note("Note d'examen")
    return matricule, nom, calculer_moyenne(note_cc, note_projet, note_examen)


def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print("Gestion des inscriptions et des résultats")
    print(UNIVERSITE)
    print(f"Année universitaire {ANNEE} - Module : {MODULE}")
    print("=" * LARGEUR)


def afficher_classement(promotion: list[Resultat]) -> None:
    """Affiche les résultats de la promotion, du premier au dernier."""
    print()
    print(f"{'Rang':<6}{'Matricule':<15}{'Nom':<22}{'Moyenne':>8} {'Mention'}")
    print("-" * LARGEUR)
    for rang, (matricule, nom, moyenne) in enumerate(classer(promotion), start=1):
        mention = determiner_mention(moyenne)
        print(f"{rang:<6}{matricule:<15}{nom:<22}{moyenne:>8.2f} {mention}")


def afficher_statistiques(promotion: list[Resultat]) -> None:
    """Affiche l'effectif, la moyenne de classe, les extrêmes et les décisions."""
    classement = classer(promotion)
    _, meilleur_nom, meilleure_moyenne = classement[0]
    _, dernier_nom, derniere_moyenne = classement[-1]
    valides, rattrapages, ajournes = compter_decisions(promotion)

    print()
    print(f"Effectif              : {len(promotion)}")
    print(f"Moyenne de la classe : {calculer_moyenne_classe(promotion):.2f}")
    print(f"Meilleure moyenne     : {meilleure_moyenne:.2f} ({meilleur_nom})")
    print(f"Moyenne la plus basse : {derniere_moyenne:.2f} ({dernier_nom})")
    print(f"Validés               : {valides}")
    print(f"Rattrapages           : {rattrapages}")
    print(f"Ajournés              : {ajournes}")
    print(f"Taux de réussite      : {valides / len(promotion):.1%}")


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    promotion = creer_promotion_exemple()
    afficher_entete()

    while True:
        print()
        print("1. Ajouter un étudiant")
        print("2. Afficher le classement")
        print("3. Afficher les statistiques")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                resultat = saisir_resultat()
                promotion.append(resultat)
                _, nom, moyenne = resultat
                print(f"{nom} : {moyenne:.2f} ({determiner_decision(moyenne)})")
            case "2":
                afficher_classement(promotion)
            case "3":
                afficher_statistiques(promotion)
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez 1, 2, 3 ou 0.")


if __name__ == "__main__":
    main()