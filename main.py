# Application de scolarité de l'UIN — étape 3 : menu, contrôle des notes, mention, décision.

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7
LARGEUR = 44

print("=" * LARGEUR)
print("Gestion des inscriptions et des résultats")
print(UNIVERSITE)
print(f"Année universitaire {ANNEE}")
print("=" * LARGEUR)

while True:
    print()
    print("1. Saisir les notes d'un étudiant")
    print("2. Afficher le barème des mentions")
    print("0. Quitter")
    choix = input("Votre choix : ").strip()

    match choix:
        case "1":
            nom = input("Nom et prénom de l'étudiant : ").strip().title()
            matricule = input("Matricule : ").strip().upper()
            module = input("Module : ").strip()

            while True:
                note_cc = float(input("Note de contrôle continu : "))
                if 0 <= note_cc <= 20:
                    break
                print("La note doit être comprise entre 0 et 20.")

            while True:
                note_projet = float(input("Note de projet : "))
                if 0 <= note_projet <= 20:
                    break
                print("La note doit être comprise entre 0 et 20.")

            while True:
                note_examen = float(input("Note d'examen : "))
                if 0 <= note_examen <= 20:
                    break
                print("La note doit être comprise entre 0 et 20.")

            moyenne = (
                note_cc * POIDS_CC
                + note_projet * POIDS_PROJET
                + note_examen * POIDS_EXAMEN
            )

            if moyenne >= 18:
                mention = "Excellent"
            elif moyenne >= 16:
                mention = "Très bien"
            elif moyenne >= 14:
                mention = "Bien"
            elif moyenne >= 12:
                mention = "Assez bien"
            elif moyenne >= 10:
                mention = "Passable"
            else:
                mention = "Insuffisant"

            if moyenne >= SEUIL_VALIDATION:
                decision = "Validé"
            elif moyenne >= SEUIL_RATTRAPAGE:
                decision = "Rattrapage"
            else:
                decision = "Ajourné"

            print()
            print("-" * LARGEUR)
            print(f"Étudiant : {nom}")
            print(f"Matricule : {matricule}")
            print(f"Module : {module}")
            print("-" * LARGEUR)
            print(f"{'Contrôle continu':<20}{POIDS_CC:>6.0%}{note_cc:>10.2f}")
            print(f"{'Projet':<20}{POIDS_PROJET:>6.0%}{note_projet:>10.2f}")
            print(f"{'Examen final':<20}{POIDS_EXAMEN:>6.0%}{note_examen:>10.2f}")
            print("-" * LARGEUR)
            print(f"{'Moyenne du module':<26}{moyenne:>10.2f} / 20")
            print(f"{'Mention':<26}{mention:>10}")
            print(f"{'Décision':<26}{decision:>10}")
            print("=" * LARGEUR)
        case "2":
            print()
            print("Barème des mentions")
            print("  18 et plus : Excellent")
            print("  de 16 à 18 : Très bien")
            print("  de 14 à 16 : Bien")
            print("  de 12 à 14 : Assez bien")
            print("  de 10 à 12 : Passable")
            print("  moins de 10 : Insuffisant")
        case "0":
            print("Fin du programme. Jazakoumoullahou Khayran !")
            break
        case _:
            print("Choix invalide : tapez 1, 2 ou 0.")