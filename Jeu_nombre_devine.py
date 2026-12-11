"""TP n°2 : Faire deviner un nombre entre 1 et 100 à l'utilisateur, avec des indices <plus grand > / <plus petit> à chaque essai."""
#------------------------------------------------------------------------------------------------------------------------------------------
# By Sunrise Alliance Moses DEV_001 💚🥪✈️
#------------------------------------------------------------------------------------------------------------------------------------------
import random

# Choisissons un nombre entre 1 et 100
nombre_secret = random.randint(1, 100)

# nombre de tentatives
nombre_tentative = 0

# Pour essayer plusieurs fois que possible.
# On ne sort pas de la boucle pour donner à l'utilisateur un plan gratuit illimité jusqu'à trouver le nombre secret.
while True:
    try:
        user_devine = int(input("Choisissez un nombre entre 1 et 100 : "))

        # À chaque essai, le nombre de tentatives augmente de 1
        nombre_tentative += 1

        # Comparaison avec le nombre à deviner
        if user_devine < nombre_secret:
            print(f"C'est trop petit. Tentative {nombre_tentative} : ")
        elif user_devine > nombre_secret:
            print(f"C'est trop grand. Tentative {nombre_tentative} : ")

        # Si aucune condition n'est vraie
        else:
            print("Bravooooooooooooooooooooooooooo ! tu as gagné 🟩 ")
            print(f"GG ! Trouvé en {nombre_tentative} tentatives 🎉🎉🎉[{nombre_secret}]🎉🎉🎉")
            break
        
    # On identifie l'erreur.
    except ValueError:
        print("Entrée invalide : veuillez saisir un nombre.")

# Fin de programme
# Exercice réussi 🟩
