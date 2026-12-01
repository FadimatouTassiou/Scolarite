"""Fixtures communes à tous les tests de l'application de scolarité."""

import pytest

from scolarite.modeles import Bourse, Etudiant, EtudiantBoursier, Module
from scolarite.registre import Registre


@pytest.fixture
def python() -> Module:
    """Le module Programmation Python, de coefficient 4."""
    return Module("Programmation Python", 4)


@pytest.fixture
def oracle() -> Module:
    """Le module SGBDR Oracle, de coefficient 3."""
    return Module("SGBDR Oracle", 3)


@pytest.fixture
def etudiante() -> Etudiant:
    """Une étudiante sans inscription."""
    return Etudiant("UIN-2024-0137", "Adam Moussa Salima", "Informatique")


@pytest.fixture
def registre(python: Module, oracle: Module, etudiante: Etudiant) -> Registre:
    """Un registre de deux modules et deux étudiants, dont un boursier, sans note."""
    registre = Registre()
    registre.ajouter_module(python)
    registre.ajouter_module(oracle)
    registre.ajouter_etudiant(etudiante)
    registre.ajouter_etudiant(
        EtudiantBoursier(
            "UIN-2024-0092", "Kader Seyni", "Télécommunications", Bourse("ANAB", 100)
        )
    )
    for matricule in ["UIN-2024-0137", "UIN-2024-0092"]:
        registre.inscrire(matricule, "Programmation Python")
        registre.inscrire(matricule, "SGBDR Oracle")
    return registre
