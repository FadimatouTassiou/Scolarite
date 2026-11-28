
# Application de scolarité de l'UIN — étape 2 : saisie des notes et moyenne d'un module.
UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
LARGEUR = 44
print("=" * LARGEUR)
print("Gestion des inscriptions et des résultats")
print(UNIVERSITE)
print(f"Année universitaire {ANNEE}")
print("=" * LARGEUR)
nom = input("Nom et prénom de l'étudiant : ").strip().title()
matricule = input("Matricule : ").strip().upper()
module = input("Module : ").strip()
note_cc = float(input("Note de contrôle continu : "))
note_projet = float(input("Note de projet : "))
note_examen = float(input("Note d'examen : "))
moyenne = note_cc * POIDS_CC + note_projet * POIDS_PROJET + note_examen * POIDS_EXAMEN
print()
print("-" * LARGEUR)
print(f"Étudiant : {nom}")
print(f"Matricule : {matricule}")
print(f"Module: {module}")
print("-" * LARGEUR)
print(f"{'Contrôle continu':<20}{POIDS_CC:>6.0%}{note_cc:>10.2f}")
print(f"{'Projet':<20}{POIDS_PROJET:>6.0%}{note_projet:>10.2f}")
print(f"{'Examen final':<20}{POIDS_EXAMEN:>6.0%}{note_examen:>10.2f}")
print("-" * LARGEUR)
print(f"{'Moyenne du module':<26}{moyenne:>10.2f} / 20")
print("=" * LARGEUR)