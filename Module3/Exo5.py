def nettoyer_chaine(texte):
    texte=texte.strip()
    texte=texte.lower()
    return texte

def creer_email_etudiant(prenom, nom, annee):
    prenom=nettoyer_chaine(prenom)
    nom=nettoyer_chaine(nom)
    email= prenom+"."+nom+str(annee)+"@estlc.cm"
    return email

prenom=input("Entrer votre prenom: ")
nom=input("Entrer votre nom: ")
annee=input("Entrer votre annee: ")
result=creer_email_etudiant(prenom, nom, annee)
print(f"Votre email es: {result}")



