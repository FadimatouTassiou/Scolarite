"""Types et constantes de l'application de scolarité."""

COEFFICIENTS = {
    "Programmation Python": 4,
    "SGBDR Oracle": 3,
    "Recherche opérationnelle": 3,
}

type Inscription = tuple[str, str]
type Fiches = dict[str, dict[str, str]]
type Notes = dict[str, dict[str, float]]
