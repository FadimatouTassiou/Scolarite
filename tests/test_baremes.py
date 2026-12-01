"""Tests des barèmes : mentions et décisions."""

import pytest

from scolarite.baremes import Decision, Mention


@pytest.mark.parametrize(
    ("moyenne", "attendue"),
    [
        (20, Mention.EXCELLENT),
        (18, Mention.EXCELLENT),
        (17.99, Mention.TRES_BIEN),
        (16, Mention.TRES_BIEN),
        (14, Mention.BIEN),
        (12, Mention.ASSEZ_BIEN),
        (10, Mention.PASSABLE),
        (9.99, Mention.INSUFFISANT),
        (0, Mention.INSUFFISANT),
    ],
)
def test_mention_depuis_moyenne(moyenne: float, attendue: Mention) -> None:
    assert Mention.depuis_moyenne(moyenne) is attendue


@pytest.mark.parametrize(
    ("note", "attendue"),
    [
        (10, Decision.VALIDE),
        (9.99, Decision.RATTRAPAGE),
        (7, Decision.RATTRAPAGE),
        (6.99, Decision.AJOURNE),
        (None, Decision.NON_NOTE),
    ],
)
def test_decision_depuis_note(note: float | None, attendue: Decision) -> None:
    assert Decision.depuis_note(note) is attendue


def test_une_mention_s_affiche_par_son_libelle() -> None:
    assert f"{Mention.TRES_BIEN}" == "Très bien"
