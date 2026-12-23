import random
nombre = random.randint(1, 100)
print("Devine le nombre entre 1 et 100")
reponse = 0
essais = 0
while reponse != nombre:
    reponse = int(input("Ton choix : "))
    essais += 1
    if reponse < nombre:
        print("Plus grand")
    elif reponse > nombre:
        print("Plus petit")
print("Bravo, trouvé en", essais, "essais !")
