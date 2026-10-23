num=float(input("Digite um número: "))
cont=0
while num>=0:
    cont=cont+1
    if cont==1:
        ultimo=num
    elif cont==2:
        penultimo=ultimo
        ultimo=num
    elif cont>=3:
        antepenultimo=penultimo
        penultimo=ultimo
        ultimo=num
    num=float(input("Digite um número: "))    
if cont>=3:
    print("media dos 3 ultimos: ")
    print((ultimo+penultimo+antepenultimo)/3)
else:
    print("Não há 3 positivos")


