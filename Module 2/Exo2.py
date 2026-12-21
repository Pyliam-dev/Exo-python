def calculer_dose(poids_kg, dose_par_kg):
    result=poids_kg*dose_par_kg
    return result
def plafonner_dose(dose, dose_max_autorisee):
    
    if dose>dose_max_autorisee:
        return dose_max_autorisee
    else:
        return dose

def prescrire_medicament(poids_kg, dose_par_kg, dose_max):
    dose=calculer_dose(poids_kg,dose_par_kg)
    dose_final=plafonner_dose(dose,dose_max_autorisee)
    return dose_final
try:
    poids_kg=int(input("Entrer votre poids: "))
    dose_par_kg=int(input("Combien de dose: "))
    dose_max=int(input("Entrer la dose maximal: "))
    prescrire_medicament(poids_kg, dose_par_kg, dose_max)
except:
    print("Entrer un nombre valide")



