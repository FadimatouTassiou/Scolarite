"""Types, constantes et données d'exemple de l'application de scolarité."""

COEFFICIENTS = {
    "Programmation Python": 4,
    "SGBDR Oracle": 3,
    "Recherche opérationnelle": 3,
}

type Inscription = tuple[str, str]
type Fiches = dict[str, dict[str, str]]
type Notes = dict[str, dict[str, float]]


def creer_etudiants_exemple() -> Fiches:
    """Renvoie les fiches de quelques étudiants."""
    return {
        "UIN-2024-0137": {"nom": "Adam Moussa Salima", "filiere": "Informatique"},
        "UIN-2024-0092": {"nom": "Kader Seyni", "filiere": "Télécommunications"},
        "UIN-2024-0021": {"nom": "Sita Halidou Aïcha", "filiere": "Informatique"},
        "UIN-2024-0158": {"nom": "Yacouba Tanko", "filiere": "Informatique"},
        "UIN-2024-0075": {"nom": "Hama Maliki Rakiatou", "filiere": "Télécommunications"},
        "UIN-2023-0210": {"nom": "Abdoul Aziz Moussa", "filiere": "Informatique"},
    }


def creer_notes_exemple() -> Notes:
    """Renvoie des notes fictives ; un étudiant n'a pas été noté dans un module."""
    return {
        "UIN-2024-0137": {
            "Programmation Python": 13.5,
            "SGBDR Oracle": 12.0,
            "Recherche opérationnelle": 14.5,
        },
        "UIN-2024-0092": {
            "Programmation Python": 9.3,
            "SGBDR Oracle": 11.0,
            "Recherche opérationnelle": 8.5,
        },
        "UIN-2024-0021": {
            "Programmation Python": 18.5,
            "SGBDR Oracle": 16.0,
            "Recherche opérationnelle": 17.5,
        },
        "UIN-2024-0158": {"Programmation Python": 6.4, "SGBDR Oracle": 7.5},
        "UIN-2024-0075": {
            "Programmation Python": 11.2,
            "SGBDR Oracle": 13.0,
            "Recherche opérationnelle": 10.5,
        },
        "UIN-2023-0210": {
            "Programmation Python": 15.8,
            "SGBDR Oracle": 14.0,
            "Recherche opérationnelle": 12.5,
        },
    }


def creer_inscriptions_exemple(etudiants: Fiches) -> list[Inscription]:
    """Inscrit chaque étudiant à chaque module, avec une inscription saisie deux fois."""
    inscriptions = [
        (matricule, module) for matricule in etudiants for module in COEFFICIENTS
    ]
    inscriptions.append(("UIN-2024-0092", "SGBDR Oracle"))
    return inscriptions