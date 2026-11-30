"""Affichages de l'application de scolarité."""

from datetime import date

from scolarite.baremes import Decision
from scolarite.modeles import Etudiant, EtudiantBoursier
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
    if isinstance(etudiant, EtudiantBoursier):
        print(f"Bourse : {etudiant.bourse}")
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
        print(f"{'Décision du jury':<36}{etudiant.decision:>8}")
        print(f"{'Frais de scolarité':<36}{etudiant.calculer_frais():>8} FCFA")


def afficher_classement(registre: Registre) -> None:
    """Affiche le classement général des étudiants notés."""
    print()
    print(f"{'Rang':<6}{'Nom':<24}{'Moyenne':>8}  {'Mention':<12}Décision")
    print("-" * LARGEUR)
    for rang, etudiant in enumerate(registre.classement(), start=1):
        moyenne = etudiant.moyenne_generale
        if moyenne is not None:
            print(
                f"{rang:<6}{etudiant.nom:<24}{moyenne:>8.2f}  "
                f"{etudiant.mention:<12}{etudiant.decision}"
            )


def afficher_filieres(registre: Registre) -> None:
    """Affiche les étudiants de chaque filière."""
    print()
    for filiere, etudiants in registre.par_filiere().items():
        print(f"{filiere} ({len(etudiants)})")
        for etudiant in etudiants:
            print(f"  {etudiant}")


def afficher_bilan(registre: Registre) -> None:
    """Affiche le nombre d'étudiants par décision et le total des frais attendus."""
    print()
    counts = {decision: 0 for decision in Decision}
    for etudiant in registre.etudiants:
        counts[etudiant.decision] += 1
    for decision, nombre in counts.items():
        print(f"{decision:<15} : {nombre}")
    total_frais = sum(etudiant.calculer_frais() for etudiant in registre.etudiants)
    print()
    print(f"Frais de scolarité attendus : {total_frais} FCFA")


def afficher_controle(registre: Registre) -> None:
    """Signale les inscriptions pour lesquelles aucune note n'est enregistrée."""
    print()
    print(f"Étudiants : {len(registre)} - modules : {len(registre.modules)}")
    print("Inscriptions sans note :")
    for etudiant, inscription in registre.inscriptions_sans_note():
        print(f"  {etudiant.nom} - {inscription.module.nom}")