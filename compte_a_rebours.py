"""TP n°4 : Compte à rebours - Afficher les nombres à partir d'un nombre donné jusqu'à 1, puis «Décollage !» """
#------------------------------------------------------------------------------------------------------------------------------------------
# By Sunrise Alliance Moses DEV_001 💚🥪✈️
#------------------------------------------------------------------------------------------------------------------------------------------ 

# Récupération du nombre à rebours
nombre_rebours = input("Entre le nombre à rebours : ")

if not nombre_rebours.isdecimal():
    print(f"Erreur : '{nombre_rebours}' n'est pas un nombre.")
    raise SystemExit("Fin du processus.")
else:
    # Conversion en entier
    compteur = int(nombre_rebours)

# Lancement du décompte
while compteur >= 1:
    print(compteur)
    compteur -= 1

# On sort de la boucle
print("Décollage !")

# Fin de programme
# Exercice réussi 🟩
