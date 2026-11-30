"""Les classes du domaine : Module, Bourse, Inscription, Etudiant et EtudiantBoursier."""

from dataclasses import dataclass

from scolarite.baremes import Decision, Mention
from scolarite.erreurs import (
    InscriptionExistanteError,
    InscriptionInconnueError,
    NoteInvalideError,
)


@dataclass(frozen=True)
class Module:
    """Un module d'enseignement et son coefficient."""

    nom: str
    coefficient: int

    def __str__(self) -> str:
        return f"{self.nom} (coefficient {self.coefficient})"


@dataclass(frozen=True)
class Bourse:
    """Une bourse : l'organisme qui l'accorde et la part des frais qu'il prend en charge."""

    organisme: str
    taux: int

    def __post_init__(self) -> None:
        if not 0 < self.taux <= 100:
            raise ValueError(f"Taux de prise en charge incorrect : {self.taux} %.")

    def __str__(self) -> str:
        return f"{self.organisme} ({self.taux} %)"


class Inscription:
    """L'inscription d'un étudiant à un module, avec sa note s'il a été noté."""

    NOTE_MIN = 0
    NOTE_MAX = 20

    def __init__(self, module: Module) -> None:
        self.module = module
        self._note: float | None = None

    @property
    def note(self) -> float | None:
        """La note obtenue, ou None si l'étudiant n'a pas encore été noté."""
        return self._note

    @note.setter
    def note(self, valeur: float) -> None:
        if not self.NOTE_MIN <= valeur <= self.NOTE_MAX:
            raise NoteInvalideError(
                f"La note {valeur} n'est pas comprise entre "
                f"{self.NOTE_MIN} et {self.NOTE_MAX}."
            )
        self._note = valeur

    @property
    def decision(self) -> Decision:
        """La décision pour ce module."""
        return Decision.depuis_note(self._note)

    def __repr__(self) -> str:
        return f"Inscription({self.module!r}, note={self._note})"


class Etudiant:
    """Un étudiant, avec ses inscriptions aux modules."""

    FRAIS_SCOLARITE = 300_000

    def __init__(self, matricule: str, nom: str, filiere: str) -> None:
        self._matricule = matricule
        self.nom = nom
        self.filiere = filiere
        self._inscriptions: dict[str, Inscription] = {}

    @property
    def matricule(self) -> str:
        """Le matricule, fixé à la création et non modifiable."""
        return self._matricule

    @property
    def inscriptions(self) -> list[Inscription]:
        """La liste des inscriptions, dans l'ordre où elles ont été prises."""
        return list(self._inscriptions.values())

    def inscrire(self, module: Module) -> Inscription:
        """Inscrit l'étudiant au module et renvoie l'inscription créée."""
        if module.nom in self._inscriptions:
            raise InscriptionExistanteError(
                f"{self.nom} est déjà inscrit au module {module.nom}."
            )
        inscription = Inscription(module)
        self._inscriptions[module.nom] = inscription
        return inscription

    def chercher_inscription(self, nom_module: str) -> Inscription:
        """Renvoie l'inscription au module, ou lève InscriptionInconnueError."""
        if nom_module not in self._inscriptions:
            raise InscriptionInconnueError(
                f"{self.nom} n'est pas inscrit au module {nom_module}."
            )
        return self._inscriptions[nom_module]

    def noter(self, nom_module: str, note: float) -> None:
        """Enregistre la note de l'étudiant dans un module où il est inscrit."""
        self.chercher_inscription(nom_module).note = note

    @property
    def moyenne_generale(self) -> float | None:
        """La moyenne des modules notés, pondérée par les coefficients, ou None."""
        points = 0.0
        coefficients = 0
        for inscription in self._inscriptions.values():
            if inscription.note is not None:
                points += inscription.note * inscription.module.coefficient
                coefficients += inscription.module.coefficient
        if coefficients == 0:
            return None
        return points / coefficients

    @property
    def mention(self) -> Mention | None:
        """La mention correspondant à la moyenne générale, ou None."""
        moyenne = self.moyenne_generale
        if moyenne is None:
            return None
        return Mention.depuis_moyenne(moyenne)

    @property
    def decision(self) -> Decision:
        """La décision du jury d'après la moyenne générale."""
        return Decision.depuis_note(self.moyenne_generale)

    def calculer_frais(self) -> int:
        """Renvoie les frais de scolarité à la charge de l'étudiant, en francs CFA."""
        return self.FRAIS_SCOLARITE

    def __repr__(self) -> str:
        return f"Etudiant({self.matricule!r}, {self.nom!r}, {self.filiere!r})"

    def __str__(self) -> str:
        return f"{self.nom} ({self.matricule})"

    def __eq__(self, autre: object) -> bool:
        if not isinstance(autre, Etudiant):
            return NotImplemented
        return self.matricule == autre.matricule


class EtudiantBoursier(Etudiant):
    """Un étudiant dont une bourse prend en charge tout ou partie des frais."""

    def __init__(
        self, matricule: str, nom: str, filiere: str, bourse: Bourse
    ) -> None:
        super().__init__(matricule, nom, filiere)
        self.bourse = bourse

    def calculer_frais(self) -> int:
        """Renvoie les frais restant à la charge de l'étudiant, bourse déduite."""
        return super().calculer_frais() * (100 - self.bourse.taux) // 100

    def __repr__(self) -> str:
        return (
            f"EtudiantBoursier({self.matricule!r}, {self.nom!r}, "
            f"{self.filiere!r}, {self.bourse!r})"
        )

    def __str__(self) -> str:
        return f"{super().__str__()}, boursier {self.bourse}"