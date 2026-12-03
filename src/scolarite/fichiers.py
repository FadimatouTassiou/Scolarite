"""Lecture et écriture des données de la scolarité dans des fichiers CSV et JSON."""

import csv
import json
from datetime import date
from pathlib import Path

from scolarite.erreurs import ScolariteError, StockageError
from scolarite.modeles import Bourse, Etudiant, EtudiantBoursier, Module
from scolarite.registre import Registre
from scolarite.stockage import Stockage

SEPARATEUR = ";"


def lire_note(texte: str) -> float:
    """Convertit un texte en note ; lève ValueError si ce n'est pas un nombre."""
    try:
        return float(texte.replace(",", "."))
    except ValueError as erreur:
        raise ValueError(f"« {texte} » n'est pas un nombre") from erreur


def lire_lignes(chemin: Path) -> list[tuple[int, dict[str, str]]]:
    """Renvoie les lignes d'un fichier CSV, chacune avec son numéro dans le fichier."""
    try:
        with chemin.open(encoding="utf-8-sig", newline="") as fichier:
            lecteur = csv.DictReader(fichier, delimiter=SEPARATEUR)
            return [(lecteur.line_num, ligne) for ligne in lecteur]

    except FileNotFoundError as erreur:
        raise StockageError(
            f"Fichier de données introuvable : {chemin}"
        ) from erreur


def ecrire_lignes(
    chemin: Path,
    titres: list[str],
    lignes: list[list[object]]
) -> None:
    """Écrit un fichier CSV : la ligne de titres, puis les lignes de données."""
    with chemin.open("w", encoding="utf-8", newline="") as fichier:
        redacteur = csv.writer(fichier, delimiter=SEPARATEUR)
        redacteur.writerow(titres)
        redacteur.writerows(lignes)


def creer_etudiant(ligne: dict[str, str]) -> Etudiant:
    """Crée un étudiant, boursier ou non, à partir d'une ligne du fichier."""
    mat = (
        ligne.get("matricule")
        or ligne.get("num_etu")
        or ""
    ).strip()

    nom = (
        ligne.get("nom")
        or ligne.get("nom_etu")
        or ""
    ).strip()

    filiere = (ligne.get("filiere") or "").strip()

    org = (
        ligne.get("organisme")
        or ligne.get("organisme_bourse")
        or ""
    ).strip()

    taux_str = (
        ligne.get("taux")
        or ligne.get("taux_bourse")
        or ""
    ).strip()

    if org and taux_str:
        bourse = Bourse(org, int(taux_str))
        return EtudiantBoursier(mat, nom, filiere, bourse)

    return Etudiant(mat, nom, filiere)


class StockageCSV(Stockage):
    """Conserve les données de la scolarité dans quatre fichiers CSV d'un dossier."""

    def __init__(self, dossier: Path) -> None:
        self.dossier = dossier

    def charger(self) -> tuple[Registre, list[str]]:
        """Construit le registre à partir des fichiers CSV."""
        registre = Registre()
        anomalies: list[str] = []

        # 1. Modules
        for _, ligne in lire_lignes(self.dossier / "modules.csv"):
            nom = (
                ligne.get("nom")
                or ligne.get("intitule_ue")
                or ""
            ).strip()

            coef = (
                ligne.get("coefficient")
                or ligne.get("credit_ue")
                or ""
            ).strip()

            if nom and coef:
                registre.ajouter_module(Module(nom, int(coef)))

        # 2. Étudiants
        for _, ligne in lire_lignes(self.dossier / "etudiants.csv"):
            registre.ajouter_etudiant(creer_etudiant(ligne))

        # 3. Inscriptions
        fichier_inscr = self.dossier / "inscriptions.csv"

        if fichier_inscr.exists():
            for numero, ligne in lire_lignes(fichier_inscr):
                try:
                    mat = (
                        ligne.get("matricule")
                        or ligne.get("num_etu")
                        or ""
                    ).strip()

                    mod = (
                        ligne.get("module")
                        or ligne.get("intitule_ue")
                        or ""
                    ).strip()

                    if mat and mod:
                        registre.inscrire(mat, mod)

                except ScolariteError as erreur:
                    anomalies.append(
                        f"inscriptions.csv, ligne {numero} : {erreur}"
                    )

        # 4. Notes / Évaluations
        fichier_notes = self.dossier / "notes.csv"

        if not fichier_notes.exists():
            fichier_notes = self.dossier / "evaluations.csv"

        for numero, ligne in lire_lignes(fichier_notes):
            try:
                if None in ligne.values():
                    raise ValueError("ligne incomplète")

                mat = (
                    ligne.get("matricule")
                    or ligne.get("num_etu")
                    or ""
                ).strip()

                mod = (
                    ligne.get("module")
                    or ligne.get("intitule_ue")
                    or ""
                ).strip()

                val_note = (ligne.get("note") or "").strip()

                if mat and mod:
                    try:
                        registre.chercher_etudiant(mat).chercher_inscription(mod)

                    except ScolariteError:
                        registre.inscrire(mat, mod)

                    if val_note:
                        note = lire_note(val_note)
                        registre.enregistrer_note(mat, mod, note)

            except (ValueError, ScolariteError) as erreur:
                anomalies.append(
                    f"notes.csv, ligne {numero} : {erreur}"
                )

        return registre, anomalies

    def enregistrer_tout(self, registre: Registre) -> None:
        """Écrit les quatre fichiers CSV à partir du registre."""
        self.dossier.mkdir(parents=True, exist_ok=True)

        ecrire_lignes(
            self.dossier / "modules.csv",
            ["nom", "coefficient"],
            [
                [module.nom, module.coefficient]
                for module in registre.modules
            ],
        )

        etudiants: list[list[object]] = []
        inscriptions: list[list[object]] = []

        for etudiant in registre.etudiants:
            ligne: list[object] = [
                etudiant.matricule,
                etudiant.nom,
                etudiant.filiere,
                "",
                "",
            ]

            if isinstance(etudiant, EtudiantBoursier):
                ligne[3:] = [
                    etudiant.bourse.organisme,
                    etudiant.bourse.taux,
                ]

            etudiants.append(ligne)

            for inscription in etudiant.inscriptions:
                inscriptions.append(
                    [etudiant.matricule, inscription.module.nom]
                )

        titres = ["matricule", "nom", "filiere", "organisme", "taux"]

        ecrire_lignes(
            self.dossier / "etudiants.csv",
            titres,
            etudiants,
        )

        ecrire_lignes(
            self.dossier / "inscriptions.csv",
            ["matricule", "module"],
            inscriptions,
        )

        self._ecrire_notes(registre)

    def enregistrer_note(
        self,
        registre: Registre,
        matricule: str,
        nom_module: str
    ) -> None:
        """Récrit le fichier notes.csv en entier."""
        self._ecrire_notes(registre)

    def enregistrer_notes(self, registre: Registre) -> None:
        """Alias de compatibilité pour réécrire toutes les notes."""
        self._ecrire_notes(registre)

    def _ecrire_notes(self, registre: Registre) -> None:
        """Écrit toutes les notes du registre dans le fichier notes.csv."""
        notes: list[list[object]] = [
            [
                etudiant.matricule,
                inscription.module.nom,
                inscription.note,
            ]
            for etudiant in registre.etudiants
            for inscription in etudiant.inscriptions
            if inscription.note is not None
        ]

        ecrire_lignes(
            self.dossier / "notes.csv",
            ["matricule", "module", "note"],
            notes,
        )


def exporter_releve(dossier: Path, etudiant: Etudiant) -> Path:
    """Écrit le relevé de l'étudiant dans un fichier JSON et renvoie son chemin."""
    moyenne = etudiant.moyenne_generale

    releve: dict[str, object] = {
        "matricule": etudiant.matricule,
        "nom": etudiant.nom,
        "filiere": etudiant.filiere,
        "notes": {
            inscription.module.nom: inscription.note
            for inscription in etudiant.inscriptions
            if inscription.note is not None
        },
        "moyenne_generale": (
            round(moyenne, 2) if moyenne is not None else None
        ),
        "mention": etudiant.mention,
        "decision": etudiant.decision,
        "frais_de_scolarite": etudiant.calculer_frais(),
        "edite_le": date.today().isoformat(),
    }

    dossier.mkdir(parents=True, exist_ok=True)

    chemin = dossier / f"releve_{etudiant.matricule}.json"

    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(releve, fichier, ensure_ascii=False, indent=2)

    return chemin