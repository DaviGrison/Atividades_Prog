codigo=1
horas=0
horastot=0
arq=open("horasfuncionarios","w")
while codigo!=0:
    codigo=int(input("Código: "))
    horassal=int(input("Valor por hora: "))
    dias=int(input("Dias trabalhados: "))
    contdias=0
    while contdias<=dias:
        horasinicio=int(input("Horas início: "))
        horasfim=int(input("Horas fim: "))
        horas=horasinicio-horasfim
        horastot=horastot+horas
        arq.write(str(horasinicio)+";"+str(horasfim)+"\n")
        contdias=contdias+1
    arq2=open("ganhosmes.txt","w")
    ganhos=horastot*horassal
    arq2.write("Código: "+str(codigo)+"\n")
    arq2.write("Valor por hora: "+str(horassal)+"\n")
    arq2.write("Dias trabalhados: "+str(dias)+"\n")
    arq2.write("Total de horas: "+str(horastot)+"\n")
    arq2.write("Total a receber: "+str(ganhos)+"\n")
    arq2.close()
arq.close()