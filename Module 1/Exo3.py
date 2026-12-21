
def convertir_devise(montant, taux_echange):
    Solde = montant * taux_echange
    return Solde


def appliquer_commission(Solde, pourcentage=0.02):
    commission = Solde * pourcentage
    montant_net = Solde - commission
    return montant_net


def operation_change(montant_initial, taux_change):
    montant_convertit = convertir_devise(montant_initial, taux_change)
    montant_net = appliquer_commission(montant_convertit)
    return montant_net


while True:
    print("\n1- Conversion")
    print("2- Appliquer la commission")
    print("3- Montant net")
    print("4- Quitter")

    try:
        choix = int(input("Entrer votre choix : "))

        match choix:
            case 1:
                montant = float(input("Entrer le montant : "))
                taux_echange = float(input("Entrer le taux : "))

                Solde = convertir_devise(montant, taux_echange)
                print(f"Votre montant est de : {Solde}")

            case 2:
                if 'Solde' not in globals():
                    print("Effectuez d'abord une conversion !")
                    continue

                montant_net = appliquer_commission(Solde)
                print(f"Votre montant net est de : {montant_net}")

            case 3:
                montant = float(input("Entrer le montant : "))
                taux_echange = float(input("Entrer le taux : "))

                montant_net = operation_change(montant, taux_echange)
                print(f"Votre montant net est de : {montant_net}")

            case 4:
                print("Au revoir !!!")
                break

            case _:
                print("Choix invalide, reessayez !")

    except ValueError:
        print("Erreur ! Veuillez entrer un nombre valide.")
