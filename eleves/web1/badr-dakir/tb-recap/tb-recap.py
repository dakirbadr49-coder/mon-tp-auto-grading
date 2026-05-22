###EX01###
 
# print(a+a) = 10 / int
# print(b+b) = 55 String
# print(a+c) = 10.0 float
# print(type(d)) = true Bool
 
# print(a+b) provoquerait une erreur car on ne peut pas mélanger un int et un string
 
###EX02###
 
# mot = "algorithme"
# print(mot[0]) = a
# print(mot[-1]) = e
# print(mot[0:4]) = algo
# print(mot[::2]) = agrtm
# print(mot[::-1]) = emhtirogla



###EX03###
  #  prenom = input("Entrez votre prénom : ")
  #  nom = input("Entrez votre nom : ")

   # print("Bonjour " + prenom + " " + nom + " !")
    #print("Vos initiales sont : " + prenom[0] + "." + nom[0] + ".")
    #print("Votre nom comporte " + str(len(prenom + " " + nom)) + " caractaire")





###EX04###
#                                                       | boucle| 

#Afficher chaque lettre d'un prénom                     |  for  | On sait combien de lettres il y a
#Demander un mot de passe jusqu'à ce qu'il soit correct | while | On ne sait pas combien de tentatives
#Calculer la somme des 100 premiers entiers             |  for  | Nombre fixe d'itérations (100)
#Lire des notes jusqu'à ce que l'utilisateur entre -1   | while | Condition inconnue à l'avance
#phrase = input("Entrez une phrase : ")

#compteur = 0
#for lettre in phrase:
  #  if lettre == " ":
      #  compteur = compteur + 1

#print("Nombre d'espaces :", compteur)  



#Règle simple : for = nombre d'étapes connu · while = on attend une condition

###EX05###



  #  phrase = input("Entrez une phrase : ")

    # compteur = 0
    # lettre in phrase:
  #   if lettre == " ":
 #    compteur = compteur + 1

   # print("Nombre d'espaces :", compteur)


# EX06
 
# for i in range (1,11):
#     print(str(i) + " au carré = " + str(i*i))
 
# i = 1
# while i <= 10:
#     print(str(i) + " au carré = " + str(i*i))
#     i = i + 1
 
 
# EX07
 
# mot = input("Veuillez entre un mot de minimum 4 caractères : ")
# while len(mot) < 4:
#     mot = input("Votre mot trop court, réessayez : ")
# res = mot[0].upper() + mot[1:].lower()
# print(res)
 
# EX08
 
# mot = input("Entrez un mot : ")
# mot_inverse = ""
# for caractere in mot:
#     mot_inverse = caractere + mot_inverse
 
# if mot == mot_inverse:
#     print(f"Bravo ! '{mot}' est un palindrome.")
# else:
#     print(f"Dommage, '{mot}' n'est pas un palindrome.")
 
# EX09
 
# mot = input("Entrez un mot : ")
# decalage = int(input("Décalage : "))
# res = ""
 
# for c in mot:
#     if "a" <= c <= "z":
#         new = chr((ord(c) - 97 + decalage) % 26 +97)
#         res = res + new
#     else:
#         res = res + c
# print(res)
 
# EX10
 
# phrase = input("Entrez une phrase : ")
# res = ""
# espace = False
 
# for c in phrase:
#     if c == " ":
#         if not espace:
#             res = res + c
#             espace = True
#     else:
#         res = res + c
#         espace = False
# print(res)