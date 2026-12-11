"""TP n°3 : Demander un nombre et afficher sa table de multiplication de 1 à 10. """
#------------------------------------------------------------------------------------------------------------------------------------------
# By Sunrise Alliance Moses DEV_001 💚🥪✈️
#------------------------------------------------------------------------------------------------------------------------------------------

# Récupération du nombre à multiplier
nombre_user = input("Entre le nombre dont tu veux voir la table de multiplication : ")

if not nombre_user.isdecimal(): # Gére des petittes erreurs
    print("Erreur :", [nombre_user], "n'est pas un nombre.")
    raise SystemExit("Fin du processus.")
else:
    number_user = int(nombre_user)

for x in range(1, 11):
    # Calcul
    resultat = number_user * x

    # Résultat
    print(f"{number_user} x {x} = {resultat}")

# Fin de programme
# Exercice réussi 🟩
