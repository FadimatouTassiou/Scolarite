"""Conservation des données de la scolarité dans une base SQLite ou PostgreSQL."""

import sqlite3
from contextlib import closing
from pathlib import Path

import psycopg

from scolarite.erreurs import StockageError
from scolarite.modeles import Bourse, Etudiant, EtudiantBoursier, Module
from scolarite.registre import Registre
from scolarite.stockage import Stockage

type LigneUE = tuple[str, int]
type LigneEtudiant = tuple[str, str, str, str | None, int | None]
type LigneEvaluation = tuple[str, str, float | None]

SCHEMA_SQLITE = """
CREATE TABLE IF NOT EXISTS ue (
    intitule_ue TEXT PRIMARY KEY,
    credit_ue INTEGER NOT NULL CHECK (credit_ue > 0)
);

CREATE TABLE IF NOT EXISTS etudiant (
    num_etu TEXT PRIMARY KEY,
    nom_etu TEXT NOT NULL,
    filiere TEXT NOT NULL,
    organisme_bourse TEXT,
    taux_bourse INTEGER CHECK (taux_bourse BETWEEN 1 AND 100)
);

CREATE TABLE IF NOT EXISTS evaluer (
    num_etu TEXT NOT NULL REFERENCES etudiant (num_etu),
    intitule_ue TEXT NOT NULL REFERENCES ue (intitule_ue),
    note REAL CHECK (note BETWEEN 0 AND 20),
    PRIMARY KEY (num_etu, intitule_ue)
);
"""

SCHEMA_POSTGRES = [
    "CREATE SCHEMA IF NOT EXISTS scolarite",
    """
    CREATE TABLE IF NOT EXISTS scolarite.ue (
        intitule_ue VARCHAR(80) PRIMARY KEY,
        credit_ue INTEGER NOT NULL CHECK (credit_ue > 0)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS scolarite.etudiant (
        num_etu VARCHAR(13) PRIMARY KEY,
        nom_etu VARCHAR(80) NOT NULL,
        filiere VARCHAR(60) NOT NULL,
        organisme_bourse VARCHAR(60),
        taux_bourse INTEGER CHECK (taux_bourse BETWEEN 1 AND 100)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS scolarite.evaluer (
        num_etu VARCHAR(13) NOT NULL REFERENCES scolarite.etudiant (num_etu),
        intitule_ue VARCHAR(80) NOT NULL REFERENCES scolarite.ue (intitule_ue),
        note NUMERIC(4, 2) CHECK (note BETWEEN 0 AND 20),
        PRIMARY KEY (num_etu, intitule_ue)
    )
    """,
]


def construire_registre(
    ues: list[LigneUE],
    etudiants: list[LigneEtudiant],
    evaluations: list[LigneEvaluation],
) -> Registre:
    """Reconstruit le registre à partir des lignes lues dans les trois tables."""
    registre = Registre()
    for intitule, credit in ues:
        registre.ajouter_module(Module(intitule, credit))

    for matricule, nom, filiere, organisme, taux in etudiants:
        if organisme is not None and taux is not None:
            bourse = Bourse(organisme, taux)
            registre.ajouter_etudiant(EtudiantBoursier(matricule, nom, filiere, bourse))
        else:
            registre.ajouter_etudiant(Etudiant(matricule, nom, filiere))

    for matricule, intitule, note in evaluations:
        registre.inscrire(matricule, intitule)
        if note is not None:
            registre.enregistrer_note(matricule, intitule, note)

    return registre


def decomposer_registre(
    registre: Registre,
) -> tuple[list[LigneUE], list[LigneEtudiant], list[LigneEvaluation]]:
    """Renvoie le contenu du registre sous forme de lignes prêtes à être insérées."""
    ues = [(module.nom, module.coefficient) for module in registre.modules]
    etudiants: list[LigneEtudiant] = []
    evaluations: list[LigneEvaluation] = []

    for etudiant in registre.etudiants:
        if isinstance(etudiant, EtudiantBoursier):
            bourse = etudiant.bourse
            etudiants.append(
                (
                    etudiant.matricule,
                    etudiant.nom,
                    etudiant.filiere,
                    bourse.organisme,
                    bourse.taux,
                )
            )
        else:
            etudiants.append(
                (etudiant.matricule, etudiant.nom, etudiant.filiere, None, None)
            )

        for inscription in etudiant.inscriptions:
            evaluations.append(
                (etudiant.matricule, inscription.module.nom, inscription.note)
            )

    return ues, etudiants, evaluations


class StockageSQLite(Stockage):
    """Conserve les données de la scolarité dans un fichier de base SQLite."""

    def __init__(self, chemin: Path) -> None:
        self.chemin = chemin

    def _connecter(self) -> sqlite3.Connection:
        """Ouvre une connexion où les clés étrangères sont vérifiées."""
        connexion = sqlite3.connect(self.chemin)
        connexion.execute("PRAGMA foreign_keys = ON")
        return connexion

    def charger(self) -> tuple[Registre, list[str]]:
        """Lit les trois tables et reconstruit le registre."""
        if not self.chemin.exists():
            raise StockageError(f"Base de données introuvable : {self.chemin}")

        with closing(self._connecter()) as connexion:
            ues = connexion.execute(
                "SELECT intitule_ue, credit_ue FROM ue ORDER BY intitule_ue"
            ).fetchall()
            etudiants = connexion.execute(
                "SELECT num_etu, nom_etu, filiere, organisme_bourse, taux_bourse "
                "FROM etudiant ORDER BY num_etu"
            ).fetchall()
            evaluations = connexion.execute(
                "SELECT num_etu, intitule_ue, note FROM evaluer "
                "ORDER BY num_etu, intitule_ue"
            ).fetchall()

        return construire_registre(ues, etudiants, evaluations), []

    def enregistrer_tout(self, registre: Registre) -> None:
        """Crée les tables au besoin, puis remplace leur contenu."""
        ues, etudiants, evaluations = decomposer_registre(registre)
        self.chemin.parent.mkdir(parents=True, exist_ok=True)
        with closing(self._connecter()) as connexion:
            connexion.executescript(SCHEMA_SQLITE)
            with connexion:
                connexion.execute("DELETE FROM evaluer")
                connexion.execute("DELETE FROM etudiant")
                connexion.execute("DELETE FROM ue")
                connexion.executemany("INSERT INTO ue VALUES (?, ?)", ues)
                connexion.executemany(
                    "INSERT INTO etudiant VALUES (?, ?, ?, ?, ?)", etudiants
                )
                connexion.executemany(
                    "INSERT INTO evaluer VALUES (?, ?, ?)", evaluations
                )

    def enregistrer_note(
        self, registre: Registre, matricule: str, nom_module: str
    ) -> None:
        """Met à jour une seule ligne de la table evaluer."""
        note = (
            registre.chercher_etudiant(matricule).chercher_inscription(nom_module).note
        )
        with closing(self._connecter()) as connexion, connexion:
            connexion.execute(
                "UPDATE evaluer SET note = ? WHERE num_etu = ? AND intitule_ue = ?",
                (note, matricule, nom_module),
            )


class StockagePostgres(Stockage):
    """Conserve les données de la scolarité dans le schéma scolarite de PostgreSQL."""

    def __init__(self, adresse: str) -> None:
        self.adresse = adresse

    def _connecter(self) -> psycopg.Connection:
        """Ouvre une connexion, ou lève StockageError si le serveur est injoignable."""
        try:
            return psycopg.connect(self.adresse, connect_timeout=5)
        except psycopg.OperationalError as erreur:
            raise StockageError("Connexion à PostgreSQL impossible.") from erreur

    def charger(self) -> tuple[Registre, list[str]]:
        """Lit les trois tables du schéma scolarite et reconstruit le registre."""
        with self._connecter() as connexion:
            ues = [
                (str(intitule), int(credit))
                for intitule, credit in connexion.execute(
                    "SELECT intitule_ue, credit_ue FROM scolarite.ue "
                    "ORDER BY intitule_ue"
                )
            ]
            etudiants: list[LigneEtudiant] = [
                (str(numero), str(nom), str(filiere), organisme, taux)
                for numero, nom, filiere, organisme, taux in connexion.execute(
                    "SELECT num_etu, nom_etu, filiere, organisme_bourse, taux_bourse "
                    "FROM scolarite.etudiant ORDER BY num_etu"
                )
            ]
            evaluations: list[LigneEvaluation] = [
                (str(numero), str(intitule), None if note is None else float(note))
                for numero, intitule, note in connexion.execute(
                    "SELECT num_etu, intitule_ue, note FROM scolarite.evaluer "
                    "ORDER BY num_etu, intitule_ue"
                )
            ]
        return construire_registre(ues, etudiants, evaluations), []

    def enregistrer_tout(self, registre: Registre) -> None:
        """Crée le schéma au besoin, puis remplace son contenu."""
        ues, etudiants, evaluations = decomposer_registre(registre)
        with self._connecter() as connexion, connexion.cursor() as curseur:
            for instruction in SCHEMA_POSTGRES:
                curseur.execute(instruction)
            curseur.execute("DELETE FROM scolarite.evaluer")
            curseur.execute("DELETE FROM scolarite.etudiant")
            curseur.execute("DELETE FROM scolarite.ue")
            curseur.executemany("INSERT INTO scolarite.ue VALUES (%s, %s)", ues)
            curseur.executemany(
                "INSERT INTO scolarite.etudiant VALUES (%s, %s, %s, %s, %s)",
                etudiants,
            )
            curseur.executemany(
                "INSERT INTO scolarite.evaluer VALUES (%s, %s, %s)", evaluations
            )

    def enregistrer_note(
        self, registre: Registre, matricule: str, nom_module: str
    ) -> None:
        """Met à jour une seule ligne de la table scolarite.evaluer."""
        note = (
            registre.chercher_etudiant(matricule).chercher_inscription(nom_module).note
        )
        with self._connecter() as connexion:
            connexion.execute(
                "UPDATE scolarite.evaluer SET note = %s "
                "WHERE num_etu = %s AND intitule_ue = %s",
                (note, matricule, nom_module),
            )
