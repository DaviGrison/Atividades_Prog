hinicio=int(input("Horário inicio: "))
hfinal=int(input("Horário final: "))
if (hinicio<0 or hinicio>24) or (hinicio<0 or hfinal>24):
    print("Horas erradas")