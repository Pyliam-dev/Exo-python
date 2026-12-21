def taux_presence(heures_absences, total_heures):
    presence=((total_heures - heures_absences) / total_heures) * 100
    return presence

def est_eligible_examen(heures_absences, total_heures):
    taux=taux_presence(heures_absences, total_heures)
    if taux < 80:
        return True
    else:
        return False
try:
    absence=int(input("Entrer le nombre d'heur d'absence: "))
    Total=int(input("Entrer le total d'heur: "))
    result=est_eligible_examen(absence,Total)
    print(result)
except:
    print("Entrer un chiffre")