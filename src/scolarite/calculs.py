"""Calculs sur les notes et contrôles sur les inscriptions, sans saisie ni affichage."""

from scolarite.donnees import COEFFICIENTS, Fiches, Inscription, Notes

SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7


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