"""Calcul de statistiques et génération de graphiques pour la scolarité."""


from scolarite.modeles import EtudiantBoursier

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from scolarite.registre import Registre


def registre_vers_dataframe(registre: Registre) -> pd.DataFrame:
    """Transforme les inscriptions du registre en un DataFrame pandas."""
    lignes: list[dict[str, object]] = []
    for etudiant in registre.etudiants:
        for inscription in etudiant.inscriptions:
            lignes.append(
                {
                    "matricule": etudiant.matricule,
                    "nom": etudiant.nom,
                    "filiere": etudiant.filiere,
                    "module": inscription.module.nom,
                    "coefficient": inscription.module.coefficient,
                    "note": inscription.note,
                    "est_boursier": isinstance(etudiant, EtudiantBoursier),
                }
            )
    return pd.DataFrame(lignes)

def calculer_statistiques_modules(df: pd.DataFrame) -> pd.DataFrame:
    """Calcule la moyenne, le min, le max et le taux de réussite par module."""
    if df.empty or "note" not in df.columns:
        return pd.DataFrame()

    df_notes = df.dropna(subset=["note"]).copy()
    if df_notes.empty:
        return pd.DataFrame()

    df_notes["admis"] = df_notes["note"] >= 10.0

    stats = df_notes.groupby("module").agg(
        moyenne=("note", "mean"),
        note_min=("note", "min"),
        note_max=("note", "max"),
        taux_reussite=("admis", lambda x: x.mean() * 100),
    )
    return stats.round(2)


def calculer_statistiques_filieres(df: pd.DataFrame) -> pd.DataFrame:
    """Calcule le nombre d'étudiants et la moyenne par filière."""
    if df.empty or "note" not in df.columns:
        return pd.DataFrame()

    df_notes = df.dropna(subset=["note"]).copy()
    stats = df_notes.groupby("filiere").agg(
        nombre_etudiants=("matricule", "nunique"),
        moyenne_filiere=("note", "mean"),
    )
    return stats.round(2)


def generer_graphique_moyennes_modules(df: pd.DataFrame, chemin_sortie: Path) -> None:
    """Génère un diagramme à barres montrant la moyenne par module."""
    stats = calculer_statistiques_modules(df)
    if stats.empty:
        return

    chemin_sortie.parent.mkdir(parents=True, exist_ok=True)
    figure, axes = plt.subplots(figsize=(8, 4.5))

    axes.bar(stats.index, stats["moyenne"], color="#3498db", edgecolor="#2980b9")
    axes.axhline(
        10.0, color="#e74c3c", linestyle="--", label="Seuil de validation (10/20)"
    )

    axes.set_title("Moyenne générale par module")
    axes.set_xlabel("Modules")
    axes.set_ylabel("Moyenne / 20")
    axes.set_ylim(0, 20)
    axes.grid(axis="y", linestyle=":", alpha=0.7)
    axes.legend()

    plt.xticks(rotation=15, ha="right")
    figure.tight_layout()
    figure.savefig(chemin_sortie, dpi=150)
    plt.close(figure)


def generer_graphique_filieres(df: pd.DataFrame, chemin_sortie: Path) -> None:
    """Génère un diagramme à barres montrant le nombre d'étudiants par filière."""
    stats = calculer_statistiques_filieres(df)
    if stats.empty:
        return

    chemin_sortie.parent.mkdir(parents=True, exist_ok=True)
    figure, axes = plt.subplots(figsize=(7, 4))

    axes.barh(
        stats.index, stats["nombre_etudiants"], color="#2ecc71", edgecolor="#27ae60"
    )
    axes.set_title("Nombre d'étudiants inscrits par filière")
    axes.set_xlabel("Nombre d'étudiants")
    axes.set_ylabel("Filière")
    axes.grid(axis="x", linestyle=":", alpha=0.7)

    figure.tight_layout()
    figure.savefig(chemin_sortie, dpi=150)
    plt.close(figure)
