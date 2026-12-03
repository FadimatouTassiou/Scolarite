"""Le contrat que doit respecter tout moyen de conserver les données de la scolarité."""

from abc import ABC, abstractmethod

from scolarite.registre import Registre


class Stockage(ABC):
    """Un moyen de charger et d'enregistrer le registre de la scolarité.

    Toutes les méthodes lèvent StockageError si les données sont inaccessibles.
    """

    @abstractmethod
    def charger(self) -> tuple[Registre, list[str]]:
        """Renvoie le registre et la liste des anomalies rencontrées."""

    @abstractmethod
    def enregistrer_tout(self, registre: Registre) -> None:
        """Enregistre l'ensemble du registre, en remplaçant ce qui était conservé."""

    @abstractmethod
    def enregistrer_note(
        self, registre: Registre, matricule: str, nom_module: str
    ) -> None:
        """Enregistre la note, déjà présente dans le registre, d'un étudiant."""
