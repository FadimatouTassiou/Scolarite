"""Le contrat que doit respecter tout moyen de conserver les données de la scolarité."""

from abc import ABC, abstractmethod

from scolarite.registre import Registre


class Stockage(ABC):
    """Un moyen de charger et d'enregistrer le registre de la scolarité."""

    @abstractmethod
    def charger(self) -> tuple[Registre, list[str]]:
        """Renvoie le registre et la liste des anomalies rencontrées."""

    @abstractmethod
    def enregistrer_notes(self, registre: Registre) -> None:
        """Enregistre toutes les notes du registre."""
