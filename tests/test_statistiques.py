"""Tests unitaires pour le module de statistiques."""

from pathlib import Path

from scolarite.modeles import Etudiant, Module
from scolarite.registre import Registre
from scolarite.statistiques import (
    calculer_statistiques_filieres,
    calculer_statistiques_modules,
    generer_graphique_moyennes_modules,
    registre_vers_dataframe,
)


def test_statistiques_registre() -> None:
    registre = Registre()
    m1 = Module("Python", 6)
    e1 = Etudiant("UIN-001", "Fatou", "Informatique")
    registre.ajouter_module(m1)
    registre.ajouter_etudiant(e1)
    registre.inscrire("UIN-001", "Python")
    registre.enregistrer_note("UIN-001", "Python", 15.0)

    df = registre_vers_dataframe(registre)
    assert len(df) == 1
    assert df.iloc[0]["note"] == 15.0

    stats_mod = calculer_statistiques_modules(df)
    assert stats_mod.loc["Python", "moyenne"] == 15.0

    stats_fil = calculer_statistiques_filieres(df)
    assert stats_fil.loc["Informatique", "nombre_etudiants"] == 1


def test_generation_graphique(tmp_path: Path) -> None:
    registre = Registre()
    m1 = Module("Python", 6)
    e1 = Etudiant("UIN-001", "Fatou", "Informatique")
    registre.ajouter_module(m1)
    registre.ajouter_etudiant(e1)
    registre.inscrire("UIN-001", "Python")
    registre.enregistrer_note("UIN-001", "Python", 14.0)

    df = registre_vers_dataframe(registre)
    fichier = tmp_path / "test.png"
    generer_graphique_moyennes_modules(df, fichier)
    assert fichier.exists()
