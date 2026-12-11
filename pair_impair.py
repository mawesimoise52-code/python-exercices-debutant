"""TP n°1 : Demander un nombre et afficher s'il est pair ou impair."""
#------------------------------------------------------------------------------------------------------------------------------------------
# By Sunrise Alliance Moses DEV_001 💚🥪✈️
#------------------------------------------------------------------------------------------------------------------------------------------

# Pour essayer plusieurs fois que possible.
# On ne sort pas de la boucle pour donner à l'utilisateur un plan gratuit illimité.
while True:
    try:
        user_nombre = int(input("Entrez un nombre : "))
        if user_nombre % 2 == 0:
            print("Nombre pair.")
        else:
            print("Nombre impair.")

    # On identifie l'erreur.
    except ValueError:
        print("Entrée invalide: veuillez saisir un nombre.")

# Fin de programme
# Exercice réussi 🟩

