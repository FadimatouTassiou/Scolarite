"""Exceptions propres à l'application de scolarité."""


class ScolariteError(Exception):
    """Erreur de l'application de scolarité ; ancêtre de toutes les autres."""


class MatriculeInconnuError(ScolariteError):
    """Aucun étudiant ne porte le matricule demandé."""


class MatriculeExistantError(ScolariteError):
    """Un étudiant porte déjà ce matricule."""


class ModuleInconnuError(ScolariteError):
    """Le module demandé n'existe pas."""


class InscriptionInconnueError(ScolariteError):
    """L'étudiant n'est pas inscrit à ce module."""


class InscriptionExistanteError(ScolariteError):
    """L'étudiant est déjà inscrit à ce module."""


class NoteInvalideError(ScolariteError):
    """La note n'est pas comprise entre la note minimale et la note maximale."""


class StockageError(ScolariteError, FileNotFoundError):
    """Les données ne peuvent pas être lues ou écrites : fichier absent, base injoignable."""
