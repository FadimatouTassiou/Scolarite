"""Lecture et écriture des données de la scolarité dans des fichiers CSV et JSON."""

import csv
import json
from datetime import date
from pathlib import Path

from scolarite.erreurs import ScolariteError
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
    with chemin.open(encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=SEPARATEUR)
        return [(lecteur.line_num, ligne) for ligne in lecteur]


def creer_etudiant(ligne: dict[str, str]) -> Etudiant:
    """Crée un étudiant, boursier ou non, à partir d'une ligne du fichier."""
    if ligne["organisme"]:
        bourse = Bourse(ligne["organisme"], int(ligne["taux"]))
        return EtudiantBoursier(
            ligne["matricule"], ligne["nom"], ligne["filiere"], bourse
        )
    return Etudiant(ligne["matricule"], ligne["nom"], ligne["filiere"])


class StockageCSV(Stockage):
    """Conserve les données de la scolarité dans quatre fichiers CSV d'un dossier."""

    def __init__(self, dossier: Path) -> None:
        self.dossier = dossier

    def charger(self) -> tuple[Registre, list[str]]:
        """Construit le registre à partir des fichiers CSV.

        Une ligne fautive est ignorée et signalée ; elle n'arrête pas le chargement.
        """
        registre = Registre()
        anomalies: list[str] = []
        for _, ligne in lire_lignes(self.dossier / "modules.csv"):
            registre.ajouter_module(Module(ligne["nom"], int(ligne["coefficient"])))
        for _, ligne in lire_lignes(self.dossier / "etudiants.csv"):
            registre.ajouter_etudiant(creer_etudiant(ligne))
        for numero, ligne in lire_lignes(self.dossier / "inscriptions.csv"):
            try:
                registre.inscrire(ligne["matricule"], ligne["module"])
            except ScolariteError as erreur:
                anomalies.append(f"inscriptions.csv, ligne {numero} : {erreur}")
        for numero, ligne in lire_lignes(self.dossier / "notes.csv"):
            try:
                if None in ligne.values():
                    raise ValueError("ligne incomplète")
                note = lire_note(ligne["note"])
                registre.enregistrer_note(ligne["matricule"], ligne["module"], note)
            except (ValueError, ScolariteError) as erreur:
                anomalies.append(f"notes.csv, ligne {numero} : {erreur}")
        return registre, anomalies

    def enregistrer_notes(self, registre: Registre) -> None:
        """Écrit toutes les notes du registre dans un fichier CSV."""
        chemin = self.dossier / "notes.csv"
        with chemin.open("w", encoding="utf-8", newline="") as fichier:
            redacteur = csv.writer(fichier, delimiter=SEPARATEUR)
            redacteur.writerow(["matricule", "module", "note"])
            for etudiant in registre.etudiants:
                for inscription in etudiant.inscriptions:
                    if inscription.note is not None:
                        redacteur.writerow(
                            [
                                etudiant.matricule,
                                inscription.module.nom,
                                inscription.note,
                            ]
                        )


def exporter_releve(dossier: Path, etudiant: Etudiant) -> Path:
    """Exporte le relevé de notes d'un étudiant au format JSON."""
    notes_etudiant = {
        i.module.nom: i.note for i in etudiant.inscriptions if i.note is not None
    }
    moyenne = etudiant.moyenne_generale

    donnees: dict[str, object] = {
        "matricule": etudiant.matricule,
        "nom": etudiant.nom,
        "filiere": etudiant.filiere,
        "notes": notes_etudiant,
        "edite_le": f"{date.today():%Y-%m-%d}",
        "moyenne_generale": round(moyenne, 2) if moyenne is not None else None,
        "mention": etudiant.mention or "Inconnu",
    }

    dossier.mkdir(parents=True, exist_ok=True)
    chemin = dossier / f"releve_{etudiant.matricule}.json"
    chemin.write_text(
        json.dumps(donnees, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return chemin
