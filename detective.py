
import random

print("\n================================")
print("       ENQUETE POLICIERE")
print("================================")

print("\nUn diamant a disparu du coffre du chateau !")
print("Tu as 3 interrogatoires pour trouver le coupable.")

suspects = ["adam", "sarah", "lucas", "emma"]

temoignages = {
    "adam": "J'etais a l'entree du chateau. J'ai entendu une porte claquer a 20h05.",
    "sarah": "Je jouais du piano. J'ai vu Lucas sortir de la cuisine.",
    "lucas": "Je preparais le diner. Je n'ai jamais quitte la cuisine.",
    "emma": "J'etais dans la bibliotheque. J'ai entendu quelqu'un pres du coffre."
}

points = 0
interroges = []

print("\n--- PHASE 1 : INTERROGATOIRES ---")

for i in range(3):

    print("\nSuspects disponibles :")

    for personne in suspects:
        if personne not in interroges:
            print("-", personne.capitalize())

    choix = input("\nQui veux-tu interroger ? ").lower()

    if choix in suspects and choix not in interroges:

        print("\nTemoignage de", choix.capitalize(), ":")
        print(temoignages[choix])

        interroges.append(choix)
        points += 10

    else:
        print("Ce suspect est indisponible ou inconnu !")

print("\n--- PHASE 2 : LES INDICES ---")

print("\nIndice 1 :")
print("Des traces de farine ont ete trouvees sur le coffre.")

print("\nIndice 2 :")
print("Une empreinte de chaussure correspond a celle de Lucas.")

print("\nIndice 3 :")
print("Sarah affirme avoir vu Lucas pres du coffre a 20h05.")

print("\n--- PHASE 3 : ACCUSATION ---")

print("\nQui est le coupable ?")
print("1 - Adam")
print("2 - Sarah")
print("3 - Lucas")
print("4 - Emma")

tentatives = 3
coupable = "lucas"

while tentatives > 0:

    accusation = input("\nEntre le nom du coupable : ").lower()

    if accusation not in suspects:
        print("Nom invalide !")
        continue

    if accusation == coupable:
        print("\nBRAVO DETECTIVE !")
        print("Tu as resolu l'affaire !")
        print("Lucas est le voleur !")
        points += 50
        break

    else:
        tentatives -= 1
        print("Mauvaise accusation !")
        print("Il te reste", tentatives, "tentative(s).")

if tentatives == 0:
    print("\nENQUETE ECHOUEE !")
    print("Le coupable etait Lucas.")

print("\n================================")
print("       RESULTAT FINAL")
print("================================")
print("Ton score :", points, "/ 80")

if points >= 70:
    print("Rang : Detective legendaire !")
elif points >= 50:
    print("Rang : Excellent detective !")
elif points >= 30:
    print("Rang : Detective en herbe !")
else:
    print("Rang : Apprenti detective !")

print("\nFin de la mission !")
