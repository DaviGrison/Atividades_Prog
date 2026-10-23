v=[]
tempcont=0
for cont in range (30):
    temp=float(input("Temperatura: "))
    v.append(temp)
    tempcont+=temp
media=tempcont/30
print("Temperatura média: ",media)
print("Temperaturas abaixo: ")
for cont in range(30):
    if v[cont]<media:
        print(v[cont])