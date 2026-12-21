def fc_maximale(age):
    fc=220-age
    return fc

def zone_endurance(age):
    fc_maximale(age)
    fc_min=fc*0.6
    fc_max=fc*0.75
    return (fc_min, fc_max)

age=int(input("Entrer votre age: "))
result=zone_endurance(age)
print(f"votre zone d'endurance est: {result}")
