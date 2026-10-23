m=[]
vet=[]
for i in range(4):
    for j in range(2):
        n=int(input("Número: "))
        vet.append(n)
    m.append(vet)
    vet=[]
print("Matriz:",m)
print()
print("Vetores: ")
for i in range(4):
    print(m[i])