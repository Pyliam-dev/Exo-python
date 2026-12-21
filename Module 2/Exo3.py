liste =[0.95, 1.32, 1.10, 1.45, 0.98, 1.28, 1.05]
def est_hyperglycemie(valeur):
        if valeur > (1.26):
            return True
        else:
            return False
def compter_alertes(releves):
    compteur=0
    for valeur in releves:
        if est_hyperglycemie(valeur):
             compteur =+1
        return compteur

resultat=compter_alertes(releves)
print(f"nombre de jour en alerte est: {resultat}")
