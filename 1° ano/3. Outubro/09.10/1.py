vet=[]
m=[]
soma=0
for l in range(3):
    for c in range(3):
        n=int(input("Número: "))
        vet.append(n)
        soma=soma+n
    m.append(vet)
    vet=[]
print("Soma total: ",soma)
print()

for l in range(3):
    print(m[l])
print()

soma2=0
soma3=0
for l in range(3):
    soma2=soma2+m[1][l]
    soma3=soma3+m[l][2]