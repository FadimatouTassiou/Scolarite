"""Affichages de l'application de scolarité."""

from datetime import date

from scolarite.calculs import determiner_decision
from scolarite.modeles import Etudiant
from scolarite.registre import Registre

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
LARGEUR = 62


def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print("Gestion des inscriptions et des résultats")
    print(UNIVERSITE)
    print(f"Année universitaire {ANNEE} - édité le {date.today():%d/%m/%Y}")
    print("=" * LARGEUR)


def afficher_releve(etudiant: Etudiant) -> None:
    """Affiche le relevé de notes d'un étudiant."""
    print()
    print(f"Étudiant : {etudiant.nom}")
    print(f"Matricule : {etudiant.matricule}")
    print(f"Filière : {etudiant.filiere}")
    print("-" * LARGEUR)
    print(f"{'Module':<30}{'Coef.':>6}{'Note':>8}  Décision")
    for inscription in etudiant.inscriptions:
        module = inscription.module
        note = "-" if inscription.note is None else f"{inscription.note:.2f}"
        print(
            f"{module.nom:<30}{module.coefficient:>6}{note:>8}  "
            f"{inscription.decision}"
        )
    print("-" * LARGEUR)
    moyenne = etudiant.moyenne_generale
    if moyenne is not None:
        print(f"{'Moyenne générale':<36}{moyenne:>8.2f}  {etudiant.mention}")


def afficher_classement(registre: Registre) -> None:
    """Affiche le classement général des étudiants notés."""
    print()
    print(f"{'Rang':<6}{'Nom':<24}{'Moyenne':>8}  {'Mention':<12}Décision")
    print("-" * LARGEUR)
    for rang, etudiant in enumerate(registre.classement(), start=1):
        moyenne = etudiant.moyenne_generale
        if moyenne is not None:
            decision = determiner_decision(moyenne)
            print(
                f"{rang:<6}{etudiant.nom:<24}{moyenne:>8.2f}  "
                f"{etudiant.mention:<12}{decision}"
            )


def afficher_filieres(registre: Registre) -> None:
    """Affiche les étudiants de chaque filière."""
    print()
    for filiere, etudiants in registre.par_filiere().items():
        print(f"{filiere} ({len(etudiants)})")
        for etudiant in etudiants:
            print(f"  {etudiant}")


def afficher_controle(registre: Registre) -> None:
    """Signale les inscriptions pour lesquelles aucune note n'est enregistrée."""
    print()
    print(f"Étudiants : {len(registre)} - modules : {len(registre.modules)}")
    print("Inscriptions sans note :")
    for etudiant, inscription in registre.inscriptions_sans_note():
        print(f"  {etudiant.nom} - {inscription.module.nom}")