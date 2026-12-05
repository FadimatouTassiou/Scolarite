# 🎓 Application de Gestion de Scolarité Universitaire

Ce projet est une application en ligne de commande (CLI) de gestion académique développée dans le cadre du cours de **Programmation Python**. Elle permet de gérer des étudiants, des modules d'enseignement, l'attribution des notes, l'édition des relevés au format JSON, ainsi que la génération de bilans statistiques et graphiques.

---

## 🚀 Fonctionnalités principales

* **Gestion du Registre Académique** : Inscription d'étudiants (boursiers ou non), gestion des modules (intitulés et coefficients), et enregistrement des évaluations.
* **Persistance de Données Polyvalente (Pattern Fabrique)** :
  * Support des fichiers flat **CSV** et exports de relevés en **JSON**.
  * Intégration de bases de données relationnelles **SQLite** et **PostgreSQL** (`psycopg3`).
* **Outil d'Importation / Migration** : CLI dédiée (`scolarite-importer`) permettant d'importer et de migrer facilement les données depuis les CSV vers la base SQLite/PostgreSQL.
* **Analyse de Données & Visualisation (pandas & Matplotlib)** :
  * Calcul automatique des moyennes par module, par filière et des taux de réussite.
  * Génération automatique de graphiques PNG (`moyennes_modules.png`, `effectifs_filieres.png`).
* **Architecture Qualité & Tests** :
  * Typage strict validé par **Mypy**.
  * Respect des normes PEP8 et formatage automatisé avec **Ruff**.
  * Suite complète de **61 tests unitaires** automatisés avec **Pytest**.

---

## 🛠️ Concepts Python appliqués

* **Programmation Orientée Objet (POO)** : Héritage (`EtudiantBoursier`), Dataclasses (`Bourse`), Enums (`StockageMode`), et hiérarchie d'exceptions personnalisées (`ScolariteError`, `StockageError`).
* **Design Patterns** : Pattern *Fabrique* (`creer_stockage`) pour basculer dynamiquement entre les moteurs de stockage via des variables d'environnement (`SCOLARITE_STOCKAGE`).
* **Analyse Vectorisée** : Utilisation de `pandas` pour traiter le registre sous forme de DataFrame sans boucles lentes.

---

## ⚡ Démarrage rapide

### 1. Installation des dépendances

```bash
uv sync
```

### 2. Lancement de l'application

Mode CSV par défaut :

```bash
uv run scolarite
```

Mode Base de données SQLite :

```bash
SCOLARITE_STOCKAGE=sqlite uv run scolarite
```

### 3. Migration des données CSV vers SQLite

```bash
uv run scolarite-importer csv sqlite
```

### 4. Contrôles de qualité et tests

```bash
# Vérification du typage
uv run mypy src

# Linter et formatage
uv run ruff check .

# Exécution de la suite de tests (61 tests)
uv run pytest
```

---

## 🚀 Instructions pour valider sur Git & GitHub

```bash
cd ~/premier_projet/scolarite
git add README.md
git commit -m "docs: ajout du README complet du projet scolarité"
git push
```