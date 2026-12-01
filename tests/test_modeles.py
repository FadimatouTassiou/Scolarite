"""Tests des classes du domaine."""

import pytest

from scolarite.baremes import Decision, Mention
from scolarite.erreurs import (
    InscriptionExistanteError,
    InscriptionInconnueError,
    NoteInvalideError,
)
from scolarite.modeles import (
    Bourse,
    Etudiant,
    EtudiantBoursier,
    Inscription,
    Module,
)


def test_une_inscription_neuve_n_a_pas_de_note(python: Module) -> None:
    inscription = Inscription(python)
    assert inscription.note is None
    assert inscription.decision is Decision.NON_NOTE


@pytest.mark.parametrize("note", [0, 10, 13.5, 20])
def test_une_note_valide_est_acceptee(python: Module, note: float) -> None:
    inscription = Inscription(python)
    inscription.note = note
    assert inscription.note == note


@pytest.mark.parametrize("note", [-0.5, 20.01, 25])
def test_une_note_hors_intervalle_est_refusee(python: Module, note: float) -> None:
    inscription = Inscription(python)
    with pytest.raises(NoteInvalideError):
        inscription.note = note
    assert inscription.note is None


def test_inscrire_ajoute_une_inscription(etudiante: Etudiant, python: Module) -> None:
    inscription = etudiante.inscrire(python)
    assert etudiante.inscriptions == [inscription]
    assert inscription.module == python


def test_inscrire_deux_fois_au_meme_module_est_refuse(
    etudiante: Etudiant, python: Module
) -> None:
    etudiante.inscrire(python)
    with pytest.raises(InscriptionExistanteError, match="déjà inscrit"):
        etudiante.inscrire(python)
    assert len(etudiante.inscriptions) == 1


def test_noter_un_module_non_suivi_est_refuse(etudiante: Etudiant) -> None:
    with pytest.raises(InscriptionInconnueError):
        etudiante.noter("Programmation Python", 12)


def test_sans_note_il_n_y_a_ni_moyenne_ni_mention(
    etudiante: Etudiant, python: Module
) -> None:
    etudiante.inscrire(python)
    assert etudiante.moyenne_generale is None
    assert etudiante.mention is None
    assert etudiante.decision is Decision.NON_NOTE


def test_la_moyenne_generale_est_ponderee_par_les_coefficients(
    etudiante: Etudiant, python: Module, oracle: Module
) -> None:
    etudiante.inscrire(python)
    etudiante.inscrire(oracle)
    etudiante.noter("Programmation Python", 13.5)
    etudiante.noter("SGBDR Oracle", 12)
    assert etudiante.moyenne_generale == pytest.approx((13.5 * 4 + 12 * 3) / 7)
    assert etudiante.mention is Mention.ASSEZ_BIEN
    assert etudiante.decision is Decision.VALIDE


def test_un_module_non_note_ne_compte_pas_dans_la_moyenne(
    etudiante: Etudiant, python: Module, oracle: Module
) -> None:
    etudiante.inscrire(python)
    etudiante.inscrire(oracle)
    etudiante.noter("Programmation Python", 15)
    assert etudiante.moyenne_generale == pytest.approx(15)


def test_deux_etudiants_de_meme_matricule_sont_egaux(etudiante: Etudiant) -> None:
    homonyme = Etudiant("UIN-2024-0137", "Autre Nom", "Télécommunications")
    assert etudiante == homonyme
    assert etudiante != Etudiant("UIN-2024-0021", "Adam Moussa Salima", "Informatique")


def test_un_etudiant_paie_les_frais_entiers(etudiante: Etudiant) -> None:
    assert etudiante.calculer_frais() == Etudiant.FRAIS_SCOLARITE


@pytest.mark.parametrize(("taux", "frais"), [(100, 0), (50, 150_000), (25, 225_000)])
def test_la_bourse_reduit_les_frais(taux: int, frais: int) -> None:
    boursier = EtudiantBoursier(
        "UIN-2024-0092", "Kader Seyni", "Télécommunications", Bourse("ANAB", taux)
    )
    assert boursier.calculer_frais() == frais


def test_un_boursier_est_un_etudiant() -> None:
    boursier = EtudiantBoursier(
        "UIN-2024-0092", "Kader Seyni", "Télécommunications", Bourse("ANAB", 100)
    )
    assert isinstance(boursier, Etudiant)
    assert "boursier ANAB" in str(boursier)


@pytest.mark.parametrize("taux", [0, -10, 101])
def test_un_taux_de_bourse_incorrect_est_refuse(taux: int) -> None:
    with pytest.raises(ValueError, match="Taux"):
        Bourse("ANAB", taux)

