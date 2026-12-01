"""Tests des saisies au clavier."""

import pytest

from scolarite.saisie import saisir_reel


def test_saisir_reel_redemande_jusqu_a_obtenir_un_nombre(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    reponses = iter(["vingt", "", "12,5"])
    monkeypatch.setattr("builtins.input", lambda message: next(reponses))
    resultat = saisir_reel("Note : ")
    assert resultat == 12.5
    assert capsys.readouterr().out.count("n'est pas un nombre") == 2
