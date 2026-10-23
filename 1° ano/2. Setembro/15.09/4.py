vet=[]
i=0
while i<10:
    num=int(input("Digite um número: "))
    vet.append(num)
    i+=1
maior=vet[0]
pos_maior=0
i=1
while i<10:
    if vet[i]>maior:
        maior=vet[i]
        pos_maior=i
    i+=1
temp=vet[0]
vet[0]=vet[pos_maior]
vet[pos_maior]=temp

i=0
while i<10:
    print(vet[i])
    i+=1