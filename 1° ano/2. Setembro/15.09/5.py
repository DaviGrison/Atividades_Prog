vet=[]
for i in range(10):
    num=int(input("Digite um número: "))
    vet.append(num)
dif=vet[0]
cont=0
vetdif=[]
for i in range(10):
    if num not in vetdif:
        cont+=1
        vetdif.append(num)
print("Valores diferentes: ",cont)
print(vetdif[i])