"""Règles de calcul de la scolarité : mention et décision."""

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