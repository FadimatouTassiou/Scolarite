"""Tests de la lecture et de l'écriture des fichiers."""

import json
from pathlib import Path

import pytest

from scolarite.fichiers import StockageCSV, exporter_releve, lire_note
from scolarite.modeles import EtudiantBoursier


@pytest.fixture
def dossier(tmp_path: Path) -> Path:
    """Un dossier temporaire contenant quatre petits fichiers de données."""
    (tmp_path / "modules.csv").write_text(
        "nom;coefficient\nProgrammation Python;4\nSGBDR Oracle;3\n",
        encoding="utf-8",
    )
    (tmp_path / "etudiants.csv").write_text(
        "matricule;nom;filiere;organisme;taux\n"
        "UIN-2024-0137;Adam Moussa Salima;Informatique;;\n"
        "UIN-2024-0092;Kader Seyni;Télécommunications;ANAB;100\n",
        encoding="utf-8",
    )
    (tmp_path / "inscriptions.csv").write_text(
        "matricule;module\n"
        "UIN-2024-0137;Programmation Python\n"
        "UIN-2024-0137;SGBDR Oracle\n"
        "UIN-2024-0092;Programmation Python\n"
        "UIN-2024-0092;Programmation Python\n",
        encoding="utf-8",
    )
    (tmp_path / "notes.csv").write_text(
        "matricule;module;note\n"
        "UIN-2024-0137;Programmation Python;13,5\n"
        "UIN-2024-0137;SGBDR Oracle;abs\n"
        "UIN-2024-0092;Programmation Python;9.3\n"
        "UIN-2024-9999;Programmation Python;12\n",
        encoding="utf-8",
    )
    return tmp_path


@pytest.mark.parametrize(
    ("texte", "attendu"), [("12", 12.0), ("13,5", 13.5), ("9.75", 9.75)]
)
def test_lire_note_accepte_le_point_et_la_virgule(texte: str, attendu: float) -> None:
    assert lire_note(texte) == attendu


def test_lire_note_refuse_un_texte_qui_n_est_pas_un_nombre() -> None:
    with pytest.raises(ValueError, match="abs"):
        lire_note("abs")


def test_charger_construit_le_registre(dossier: Path) -> None:
    registre, _ = StockageCSV(dossier).charger()
    assert len(registre) == 2
    assert [module.nom for module in registre.modules] == [
        "Programmation Python",
        "SGBDR Oracle",
    ]
    assert isinstance(registre.chercher_etudiant("UIN-2024-0092"), EtudiantBoursier)
    salima = registre.chercher_etudiant("UIN-2024-0137")
    assert salima.chercher_inscription("Programmation Python").note == 13.5


def test_charger_signale_les_lignes_fautives_avec_leur_numero(dossier: Path) -> None:
    _, anomalies = StockageCSV(dossier).charger()
    assert len(anomalies) == 3
    assert anomalies[0].startswith("inscriptions.csv, ligne 5")
    assert anomalies[1].startswith("notes.csv, ligne 3")
    assert anomalies[2].startswith("notes.csv, ligne 5")


def test_charger_sans_fichier_leve_file_not_found(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        StockageCSV(tmp_path).charger()


def test_les_notes_enregistrees_sont_relues_a_l_identique(
    dossier: Path,
) -> None:
    stockage = StockageCSV(dossier)
    registre, _ = stockage.charger()
    registre.enregistrer_note("UIN-2024-0137", "SGBDR Oracle", 12)
    stockage.enregistrer_notes(registre)
    relu, anomalies = StockageCSV(dossier).charger()
    salima = relu.chercher_etudiant("UIN-2024-0137")
    assert salima.chercher_inscription("SGBDR Oracle").note == 12
    assert [a for a in anomalies if a.startswith("notes.csv")] == []


def test_exporter_releve_ecrit_un_fichier_json(dossier: Path, tmp_path: Path) -> None:
    registre, _ = StockageCSV(dossier).charger()
    salima = registre.chercher_etudiant("UIN-2024-0137")
    chemin = exporter_releve(tmp_path / "sorties", salima)
    releve = json.loads(chemin.read_text(encoding="utf-8"))
    assert chemin.name == "releve_UIN-2024-0137.json"
    assert releve["nom"] == "Adam Moussa Salima"
    assert releve["notes"] == {"Programmation Python": 13.5}
    assert releve["mention"] == "Assez bien"
