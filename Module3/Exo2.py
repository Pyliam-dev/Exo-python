
moyennes=[12.5, 8.0, 15.0, 9.5, 11.0, 16.5]
def compter_admis(moyennes):
    admis=0
    for i in moyennes:
        if i>=10:
            admis+=1
    return admis
def taux_reussite(moyennes):
    admis=compter_admis(moyennes)
    pourcentage=(admis / len(moyennes)) * 100
    return pourcentage
def rapport_classe(moyennes):
    admis=compter_admis(moyennes)
    pourcentage=taux_reussite(moyennes)
    pourcentage=round(pourcentage, 2)
    moyenne_min=min(moyennes)
    moyenne_max=max(moyennes)
    liste={
        "Admis":admis,
        "Moyenne min":moyenne_min,
        "Moyenne Max":moyenne_max,
        "Taux reussite": pourcentage
    }
    return liste
result=rapport_classe(moyennes)
print(f"votre bulletin est: {result}")
    
