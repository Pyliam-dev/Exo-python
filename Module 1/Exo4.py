def verifier_retrait(solde, montant):
    if montant > 0 and montant % 5000 == 0 and montant <= solde:
        return True
    else:
        return False
def effectuer_retrait(solde, montant):
    if verifier_retrait(solde, montant) == True:
        nouveau_solde=solde - montant
        print(f"Votre nouveau solde est de: {nouveau_solde}")
        return nouveau_solde
    else:
        print("Retrait impossible!!!")
        print(f"Votre solde es de: {solde}")
        return solde

while True:
    try:
        montant=int(input("Entrer le montant: "))
        solde=int(input("Entrer le solde du retrait: "))
        nouveau_solde=effectuer_retrait(solde, montant)
    except:
        print("Entrer un chiffre valide")