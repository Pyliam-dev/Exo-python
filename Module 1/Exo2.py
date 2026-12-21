remboursement=0
def calculer_capacite_remboursement(revenue_mensuel):
    global remboursement
    remboursement=revenue_mensuel*0.33
    return remboursement
   
def est_solvable(revenue_mensuel, mensualite_credit):
    calculer_capacite_remboursement(revenue_mensuel)
    global remboursement
    if(mensualite_credit<= remboursement):
        return True
    else:
        return False
try:
    mensualite_credit=int(input("Entrer le montant a verse chaque mois: "))
    revenue_mensuel=int(input("Entrer votre revenue mensuel: "))
except:
    print('Entrer un montant valide')
 