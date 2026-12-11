"""TP n°6 : Calculatrice simple - Demander deux nombres et une opération (+,*,-,/) puis afficher le résultat."""
#------------------------------------------------------------------------------------------------------------------------------------------
# By Sunrise Alliance Moses DEV_001 💚🥪✈️
#------------------------------------------------------------------------------------------------------------------------------------------

# Les signes des opérations
menu = """
Voici les opérations disponibles :
    - Addition (+)
    - Soustraction (-)
    - Multiplication (*)
    - Division (/)
"""

# Les nombres négatifs sont refusés par 'isnumeric()'
# Récupération de deux nombres
nombre1 = input("Entre le premier nombre : ")
nombre2 = input("Entre le deuxième nombre : ")

# Opération
print(menu) # Affichage des opérations disponibles pour faciliter l'utilisateur
operation = input("Choisis une opération : ")

if nombre1.isnumeric() and nombre2.isnumeric():
    # Conversion en entier
    nombre1 = int(nombre1)
    nombre2 = int(nombre2)
else:
    # Arrêt du programme si ce ne sont pas de nombres.
    print("Erreur : Veuillez entrer un nombre valide.")
    raise SystemExit("Fin du processus.")

# Calcul
if operation == "+":
    reponse = nombre1 + nombre2
elif operation == "-":
    reponse = nombre1 - nombre2
elif operation == "*":
    reponse = nombre1 * nombre2

# Blocage de division si nombre = 0
elif operation == "/" and nombre2 == 0:
    #  Fin du processus : division par zéro
    print("Erreur : division par zéro impossible.")
    raise SystemExit("Fin du processus.")

elif operation == "/":
    reponse = nombre1 / nombre2

else:
    print("Erreur: opération invalide.")
    raise SystemExit("Fin du processus.")

# Affichage de la réponse
print(f"Réponse : {nombre1} {operation} {nombre2} = {reponse}")

# Fin de programme
# Exercice réussi 🟩
