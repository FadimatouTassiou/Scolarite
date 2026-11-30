"""Recherche et mise à jour dans les fiches et les notes des étudiants."""

from scolarite.donnees import COEFFICIENTS, Fiches, Notes
from scolarite.erreurs import (
    MatriculeInconnuError,
    ModuleInconnuError,
    NoteInvalideError,
)

NOTE_MIN = 0
NOTE_MAX = 20


def chercher_etudiant(etudiants: Fiches, matricule: str) -> dict[str, str]:
    """Renvoie la fiche de l'étudiant, ou lève MatriculeInconnuError."""
    if matricule not in etudiants:
        raise MatriculeInconnuError(
            f"Aucun étudiant ne porte le matricule {matricule}."
        )
    return etudiants[matricule]


def verifier_note(note: float) -> None:
    """Lève NoteInvalideError si la note n'est pas entre NOTE_MIN et NOTE_MAX."""
    if not NOTE_MIN <= note <= NOTE_MAX:
        raise NoteInvalideError(
            f"La note {note} n'est pas comprise entre {NOTE_MIN} et {NOTE_MAX}."
        )


def enregistrer_note(
    etudiants: Fiches, notes: Notes, matricule: str, module: str, note: float
) -> None:
    """Enregistre la note d'un étudiant pour un module.

    Lève MatriculeInconnuError, ModuleInconnuError ou NoteInvalideError.
    """
    chercher_etudiant(etudiants, matricule)
    if module not in COEFFICIENTS:
        raise ModuleInconnuError(f"Le module « {module} » n'existe pas.")
    verifier_note(note)
    if matricule not in notes:
        notes[matricule] = {}
    notes[matricule][module] = note