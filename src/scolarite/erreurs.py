"""Exceptions propres à l'application de scolarité."""


class ScolariteError(Exception):
    """Erreur de l'application de scolarité ; ancêtre de toutes les autres."""


class MatriculeInconnuError(ScolariteError):
    """Aucun étudiant ne porte le matricule demandé."""


class ModuleInconnuError(ScolariteError):
    """Le module demandé ne figure pas dans la liste des modules."""


class NoteInvalideError(ScolariteError):
    """La note n'est pas comprise entre la note minimale et la note maximale."""