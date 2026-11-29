
import random

print("==============================")
print("   JEU PIERRE - PAPIER - CISEAUX")
print("==============================")

# Les choix possibles
choix = ["pierre", "papier", "ciseaux"]

# Les scores
score_joueur = 0
score_ordinateur = 0

while True:

    # Demander le choix du joueur
    joueur = input("\nChoisis pierre, papier ou ciseaux (ou quitter) : ").lower()

    if joueur == "quitter":
        break

    if joueur not in choix:
        print("Choix invalide ! Recommence.")
        continue

    # Choix aléatoire de l'ordinateur
    ordinateur = random.choice(choix)

    print("Tu as choisi :", joueur)
    print("L'ordinateur a choisi :", ordinateur)

    # Déterminer le gagnant
    if joueur == ordinateur:
        print("Match nul !")

    elif (joueur == "pierre" and ordinateur == "ciseaux") or \
         (joueur == "papier" and ordinateur == "pierre") or \
         (joueur == "ciseaux" and ordinateur == "papier"):

        print("Bravo ! Tu as gagné !")
        score_joueur += 1

    else:
        print("Dommage ! L'ordinateur a gagné.")
        score_ordinateur += 1

    # Afficher les scores
    print("\n--- SCORE ---")
    print("Joueur :", score_joueur)
    print("Ordinateur :", score_ordinateur)

print("\nMerci d'avoir joué !")
print("Score final :", score_joueur, "-", score_ordinateur)
