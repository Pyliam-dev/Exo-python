def attribuer_priorite(temperature, douleur):
    if (temperature >= 40 or douleur) >=8.2:
        return (1, "urgence vital")
    elif temperature >=38.5 or douleur >=5:
        return (2,"Urgence moderee")
   
    else:
        return (3, "non urgent")

patient=[("Ali", 39.0, 4), ("Sara", 37.2, 9), ("Paul", 37.0, 2)]
def trier_patients(liste_patients):
    result=[]
    for i in liste_patients:
        nom =i[0]
        temperature=i[1]
        douleur=i[2]
        priorite=attribuer_priorite(temperature, douleur)
        result.append((nom, priorite))
        return result
        

trier_patients(patient)


