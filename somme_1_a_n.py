"""TP n°5 : Somme de 1 à N - Calculer la somme des entiers de 1 à un nombre N donné, sans formule mathématique directe """
#------------------------------------------------------------------------------------------------------------------------------------------
# By Sunrise Alliance Moses DEV_001 💚🥪✈️
#------------------------------------------------------------------------------------------------------------------------------------------ 

# Récupération du nombre N
n_user = int(input("Entre le nombre N : "))

# initialisation
n = 1
somme = 0

# Calcul de la somme
while n <= n_user:
    somme = somme + n
    n = n + 1

# Affichage du résultat
print(f"La somme des entiers de 1 à {n_user} est : {somme}")

# Note : exercice fait avec de l'aide
# J'avais mal compris l'énoncé et j'ai fait une addition simple au lieu d'une somme cumulative.
# Principe retenu : on accumule les valeurs dans une variable.
# Pas de validation de la saisie : exercice volontairement simple.

# Fin de programme
