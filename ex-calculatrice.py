# Exercice calculatrice :

a = int(input("Saisir le premier nombre : "))
b = int(input("Saisir le deuxième nombre : "))
operateur = input("Entrer l'opération : +, *, - , / ")

def operation(a, b, operateur) :
    if operateur == "+":   
        print("le  resultat de l'addition  ", a + b )
    elif operateur == "-":
        print("le  resultat de la soustraction  ", a - b )
    elif operateur == "*":
        print("le  resultat de la multiplication  ", a * b )
    elif operateur == "/":
        if b != 0:
            print("le  resultat de la division  ", a / b )
        else:
            print("Erreur : division par zéro impossible")
        
    else:
        print("Opérateur invalide")


operation(a, b, operateur)