contturmas=0
ibtot=0
while contturmas<=5:
    ib=0
    ia=0
    ic=0
    opc=int(input("1-IB 2-IA 3-IC 4-Encerrar "))
    while opc!=4:
        if opc==1:
            ib+=1
            ibtot+=1
        elif opc==2:
            ia+=1
        elif opc==3:
            ic+=1 
    if ib<ia and ib<ic:
        print("Curso mais procurado: Inglês britânico")
    elif ia<ib and ia<ic:
        print("Curso mais procurado: Inglês australiano")
    elif ic<ib and ic<ia:
        print("Curso mais procurado: Inglês canadense")
    elif ic==ib:
        print("Empate por ",ic, " de IB e IC")
    elif ic==ia:
        print("Empate por ",ic, " de IA e IC")
    elif ib==ia:
        print("Empate por ",ia, " de IA e IB")
print("Total de alunos de inglês britânico: ", ibtot)