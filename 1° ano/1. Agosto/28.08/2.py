vet=[]
for i in range(0,10):
    n=(int(input("nota: ")))
    vet.append(n)
print("pares: ")
for i in range(10):
    if vet[i]%2==0:
        print(vet[i])
print("ímpares: ")
for i in range(10):
    if vet[i]%2==1:
        print(vet[i])