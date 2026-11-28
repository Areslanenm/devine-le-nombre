
import random

print("================================")
print("       DEVINE LE NOMBRE")
print("================================")

# L'ordinateur choisit un nombre secret
nombre_secret = random.randint(1, 100)

tentatives = 0
trouve = False

print("\nJe pense à un nombre entre 1 et 100.")
print("Essaie de le deviner !\n")

while not trouve:

    try:
        proposition = int(input("Ton nombre : "))
        tentatives += 1

        if proposition < 1 or proposition > 100:
            print("Choisis un nombre entre 1 et 100 !")

        elif proposition < nombre_secret:
            print("Trop petit ! Essaie encore.")

        elif proposition > nombre_secret:
            print("Trop grand ! Essaie encore.")

        else:
            trouve = True
            print("\nBRAVOOOO ! Tu as trouvé !")
            print("Le nombre secret était :", nombre_secret)
            print("Nombre de tentatives :", tentatives)

    except ValueError:
        print("Erreur ! Entre un nombre entier.")

print("\nMerci d'avoir joué ! ❤️")
