"""Fonctions de saisie sécurisée au clavier."""


def saisir_reel(invite: str) -> float:
    """Demande un réel au clavier et redemande tant que la saisie est incorrecte."""
    while True:
        texte = input(invite).strip().replace(",", ".")
        try:
            return float(texte)
        except ValueError:
            print(f"« {texte} » n'est pas un nombre. Recommencez.")
