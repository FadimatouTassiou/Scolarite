"""Tests du registre de la scolarité."""

import pytest

from scolarite.erreurs import (
    InscriptionExistanteError,
    MatriculeExistantError,
    MatriculeInconnuError,
    ModuleInconnuError,
    NoteInvalideError,
)
from scolarite.modeles import Etudiant
from scolarite.registre import Registre


def test_un_registre_neuf_est_vide() -> None:
    registre = Registre()
    assert len(registre) == 0
    assert registre.etudiants == []
    assert registre.classement() == []


def test_chercher_un_etudiant_par_son_matricule(registre: Registre) -> None:
    etudiant = registre.chercher_etudiant("UIN-2024-0092")
    assert etudiant.nom == "Kader Seyni"


def test_chercher_un_matricule_inconnu_leve_une_exception(
    registre: Registre,
) -> None:
    with pytest.raises(MatriculeInconnuError, match="UIN-2024-9999"):
        registre.chercher_etudiant("UIN-2024-9999")


def test_ajouter_deux_fois_le_meme_matricule_est_refuse(
    registre: Registre,
) -> None:
    doublon = Etudiant("UIN-2024-0137", "Quelqu'un d'autre", "Informatique")
    with pytest.raises(MatriculeExistantError):
        registre.ajouter_etudiant(doublon)
    assert len(registre) == 2


def test_inscrire_a_un_module_inconnu_est_refuse(registre: Registre) -> None:
    with pytest.raises(ModuleInconnuError):
        registre.inscrire("UIN-2024-0137", "Java")


def test_inscrire_deux_fois_est_refuse(registre: Registre) -> None:
    with pytest.raises(InscriptionExistanteError):
        registre.inscrire("UIN-2024-0137", "SGBDR Oracle")


def test_enregistrer_une_note(registre: Registre) -> None:
    registre.enregistrer_note("UIN-2024-0137", "Programmation Python", 13.5)
    etudiant = registre.chercher_etudiant("UIN-2024-0137")
    assert etudiant.chercher_inscription("Programmation Python").note == 13.5


@pytest.mark.parametrize(
    ("matricule", "module", "note", "exception"),
    [
        ("UIN-2024-9999", "Programmation Python", 12, MatriculeInconnuError),
        ("UIN-2024-0137", "Java", 12, ModuleInconnuError),
        ("UIN-2024-0137", "Programmation Python", 25, NoteInvalideError),
    ],
)
def test_une_note_incorrecte_est_refusee_et_rien_n_est_modifie(
    registre: Registre,
    matricule: str,
    module: str,
    note: float,
    exception: type[Exception],
) -> None:
    with pytest.raises(exception):
        registre.enregistrer_note(matricule, module, note)
    assert len(registre.inscriptions_sans_note()) == 4


def test_le_classement_va_de_la_meilleure_moyenne_a_la_plus_faible(
    registre: Registre,
) -> None:
    registre.enregistrer_note("UIN-2024-0137", "Programmation Python", 13.5)
    registre.enregistrer_note("UIN-2024-0092", "Programmation Python", 9.3)
    noms = [etudiant.nom for etudiant in registre.classement()]
    assert noms == ["Adam Moussa Salima", "Kader Seyni"]


def test_le_classement_ignore_les_etudiants_sans_note(
    registre: Registre,
) -> None:
    registre.enregistrer_note("UIN-2024-0092", "SGBDR Oracle", 11)
    assert [etudiant.nom for etudiant in registre.classement()] == ["Kader Seyni"]


def test_les_etudiants_sont_regroupes_par_filiere(registre: Registre) -> None:
    groupes = registre.par_filiere()
    assert set(groupes) == {"Informatique", "Télécommunications"}
    assert [e.nom for e in groupes["Informatique"]] == ["Adam Moussa Salima"]
