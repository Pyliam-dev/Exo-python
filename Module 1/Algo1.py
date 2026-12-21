#Exercice 1- Calcul d'interet simple
interet=0
capital_initial = 1000
def calcul_interet(capital,taux,duree):
    global interet
    interet= capital*(taux/100)*duree
    return interet
def solde_final(capital,taux,duree):
    global interet
    calcul_interet(capital,taux,duree)
    interet= interet+capital_initial
    print(f"Votre solde final es de:{interet}FCFA")
def values():
    try:
        capital= float(input('Entrer votre capital: '))
        taux=int(input('Entrer le taux: '))
        duree=int(input('Entrer la duree: '))
        return capital, taux, duree
    except:
        print('Entrer un nombre valide')
        return None

while True:
    print("\n1- Calcul d'intérêt")
    print("2- Solde final")
    print("3- Quitter")

    try:
        choix = int(input("Entrer votre choix : "))

        match choix:
            case 1:
                resultat = values()

                if resultat is not None:
                    capital, taux, duree = resultat
                    interet = calcul_interet(capital, taux, duree)
                    print(f"Votre intérêt est de : {interet} FCFA")

            case 2:
                    solde_final(capital,taux,duree)

            case 3:
                print("Au revoir !!!")
                break

            case _:
                print("Choix invalide, réessayez !")

    except ValueError:
        print("Erreur ! Entrez un chiffre pour choisir une option.")



