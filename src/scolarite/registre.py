"""Le registre de la scolarité : gestion globale des étudiants et des modules."""

from scolarite.erreurs import (
    MatriculeExistantError,
    MatriculeInconnuError,
    ModuleInconnuError,
)
from scolarite.modeles import Etudiant, Inscription, Module


class Registre:
    """Conserve les modules et les étudiants de l'année universitaire."""

    def __init__(self) -> None:
        self._modules: dict[str, Module] = {}
        self._etudiants: dict[str, Etudiant] = {}

    @property
    def modules(self) -> list[Module]:
        """La liste des modules du catalogue."""
        return list(self._modules.values())

    @property
    def etudiants(self) -> list[Etudiant]:
        """La liste des étudiants inscrits."""
        return list(self._etudiants.values())

    def __len__(self) -> int:
        return len(self._etudiants)

    def ajouter_module(self, module: Module) -> None:
        """Ajoute un module au catalogue."""
        self._modules[module.nom] = module

    def ajouter_etudiant(self, etudiant: Etudiant) -> None:
        """Ajoute un étudiant au registre."""
        if etudiant.matricule in self._etudiants:
            raise MatriculeExistantError(
                f"Le matricule {etudiant.matricule} est déjà attribué."
            )
        self._etudiants[etudiant.matricule] = etudiant

    def chercher_etudiant(self, matricule: str) -> Etudiant:
        """Renvoie l'étudiant portant ce matricule, ou lève MatriculeInconnuError."""
        if matricule not in self._etudiants:
            raise MatriculeInconnuError(
                f"Aucun étudiant ne porte le matricule {matricule}."
            )
        return self._etudiants[matricule]

    def chercher_module(self, nom: str) -> Module:
        """Renvoie le module portant ce nom, ou lève ModuleInconnuError."""
        if nom not in self._modules:
            raise ModuleInconnuError(f"Le module « {nom} » n'existe pas.")
        return self._modules[nom]

    def inscrire(self, matricule: str, nom_module: str) -> None:
        """Inscrit un étudiant à un module."""
        etudiant = self.chercher_etudiant(matricule)
        etudiant.inscrire(self.chercher_module(nom_module))

    def enregistrer_note(
        self, matricule: str, nom_module: str, note: float
    ) -> None:
        """Enregistre la note d'un étudiant dans un module où il est inscrit."""
        etudiant = self.chercher_etudiant(matricule)
        self.chercher_module(nom_module)
        etudiant.noter(nom_module, note)

    def classement(self) -> list[Etudiant]:
        """Renvoie les étudiants notés, de la meilleure moyenne à la plus faible."""
        notes = [e for e in self.etudiants if e.moyenne_generale is not None]
        return sorted(notes, key=lambda e: e.moyenne_generale or 0, reverse=True)

    def par_filiere(self) -> dict[str, list[Etudiant]]:
        """Renvoie, pour chaque filière, ses étudiants triés par nom."""
        groupes: dict[str, list[Etudiant]] = {}
        for etudiant in self.etudiants:
            if etudiant.filiere not in groupes:
                groupes[etudiant.filiere] = []
            groupes[etudiant.filiere].append(etudiant)
        return {
            filiere: sorted(membres, key=lambda e: e.nom)
            for filiere, membres in groupes.items()
        }

    def inscriptions_sans_note(self) -> list[tuple[Etudiant, Inscription]]:
        """Renvoie les couples (étudiant, inscription) sans note enregistrée."""
        return [
            (etudiant, inscription)
            for etudiant in self.etudiants
            for inscription in etudiant.inscriptions
            if inscription.note is None
        ]