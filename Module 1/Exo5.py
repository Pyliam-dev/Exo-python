liste =[150000, -25000, -10000, 50000, -40000]
def filtrer_depots(transactions):
    depots=[]
    for transaction in transactions:
        if transaction>0:
            print(f"l'elements positive est: {transaction}")
            depots.append(transaction)

def filtrer_retraits(transactions):
    retrait=[]
    for transaction in transactions:
        if transaction<0:
            print(f"L'element negative est: {transaction}")
            retrait.append(transaction)
            
def bilan_mensuel(transactions):
    filtrer_depots(transactions)
    depot=sum(transactions)
    filtrer_retraits(transactions)
    retrait=sum(transactions)
    solde_net= depot+retrait
    resultat = {
        "Total depots ":depot,
        "Total retrait ": retrait,
        "Solde net ": solde_net
    }
    print(resultat)

bilan_mensuel(liste)

