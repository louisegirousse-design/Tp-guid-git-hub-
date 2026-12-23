import random

nombre_secret = random.randint(1, 100)
print("Bienvenue dans le jeu Devine le nombre !")
proposition = 0
while proposition != nombre_secret:
    proposition = int(input("Devinez le nombre entre 1 et 100 : "))
    if proposition < nombre_secret:
        print("C'est plus grand !")
    elif proposition > nombre_secret:
        print("C'est plus petit !")
print("Bravo, vous avez trouvé !")
