"""Les barèmes de la scolarité : mentions et décisions, sous forme d'énumérations."""

from enum import StrEnum

SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7


class Mention(StrEnum):
    """La mention attribuée à une moyenne sur 20."""

    EXCELLENT = "Excellent"
    TRES_BIEN = "Très bien"
    BIEN = "Bien"
    ASSEZ_BIEN = "Assez bien"
    PASSABLE = "Passable"
    INSUFFISANT = "Insuffisant"

    @classmethod
    def depuis_moyenne(cls, moyenne: float) -> Mention:
        """Renvoie la mention correspondant à une moyenne sur 20."""
        if moyenne >= 18:
            return cls.EXCELLENT
        if moyenne >= 16:
            return cls.TRES_BIEN
        if moyenne >= 14:
            return cls.BIEN
        if moyenne >= 12:
            return cls.ASSEZ_BIEN
        if moyenne >= 10:
            return cls.PASSABLE
        return cls.INSUFFISANT


class Decision(StrEnum):
    """La décision du jury pour un module ou pour l'année."""

    VALIDE = "Validé"
    RATTRAPAGE = "Rattrapage"
    AJOURNE = "Ajourné"
    NON_NOTE = "Non noté"

    @classmethod
    def depuis_note(cls, note: float | None) -> Decision:
        """Renvoie la décision correspondant à une note, ou NON_NOTE si elle manque."""
        if note is None:
            return cls.NON_NOTE
        if note >= SEUIL_VALIDATION:
            return cls.VALIDE
        if note >= SEUIL_RATTRAPAGE:
            return cls.RATTRAPAGE
        return cls.AJOURNE
