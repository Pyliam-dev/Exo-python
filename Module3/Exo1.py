notes = [14, 10, 16] 
coefficients = [3, 2, 4]
def calculer_moyenne(notes, coefficients):
    somme=0
    somme_coef=0
    for i in range(len(notes)):
        produit=notes[i]*coefficients[i]
        somme_coef=+coefficients[i]
        if somme_coef==0:
            return 0.0
        else:
            moyenne=produit/somme_coef
            return moyenne
#Exercice 12 
def obtenir_mention(moyenne):
    if moyenne<10:
        return "Ajourne"
    elif 10<=moyenne<=11.99:
        return "Passable"
    elif 12<=moyenne<13.99:
        return "Assez bien"
    elif 14<=moyenne<15.99:
        return "Bien"
    else:
        return "Tres bien"
def generer_bulletin(nom, notes, coefficients):
    moyenne=calculer_moyenne(notes, coefficients)
    mention=obtenir_mention(moyenne)
    Bulletin = {
        "Etudiant": nom,
        "Moyenne": moyenne,
        "Mention": mention
    }
    return Bulletin

result=generer_bulletin("John", notes, coefficients)
print(f"votre bulletin est: {result}")


            