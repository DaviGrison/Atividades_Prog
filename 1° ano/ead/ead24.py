import random
def preenchematriz():
    for l in range (10):
        v=[]
        for c in range(12):
            num=random.randint(0,1)
            v.append(num)
        teatro.append(v)
teatro=[]
preenchematriz()
for i in range (10):
    print(teatro[i])
fileira=int(input("Fileira: "))
encontrou=False
for coluna in range(11):
    if teatro[fileira][coluna]==0 and teatro[fileira][coluna+1]==0:
        print("Tem dois lugares livres nas poltronas",[coluna]," e ",[coluna+1])
        encontrou=True
        break
if not encontrou:
    print("Não tem dois lugares")


