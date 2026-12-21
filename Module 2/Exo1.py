def calculer_imc(poids, taille):
    imc = poids/(taille * taille)
    return imc
def interpreter_imc(imc):
    calculer_imc(poids,taille)
    if imc <(18,5):
         categorie = "Maigre"
         return categorie
    elif (18,5<imc<24,5):
         categorie = "Normal"
         return categorie
    elif (25<imc<29,9):
        categorie = "Surpoid"
        return categorie
    else:
        categorie ="Obésité"
        return categorie
    return imc
def bilan_sante(poids, taille):
    imc=calculer_imc(poids, taille)
    categorie=calculer_imc(imc) 
    print(f"IMC :{imc}- Catégorie : {categorie}")

try:
    poids=int(input("Entrer votre poids: "))
    taille=float(input("Entrer votre taille: "))
    bilan_sante(poids,taille)
except ValueError:
    print("Entrer un nombre valide")