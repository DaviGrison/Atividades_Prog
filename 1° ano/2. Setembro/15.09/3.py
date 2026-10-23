import random
dado=[0,0,0,0,0,0]
for i in range(50):
    f=random.randint(1,6)
    print(f)
    dado[f-1]=dado[f-1]+1
print(dado)
face=int(input("Percentual de qual face?"))
print(str(dado[face-1]*2)+"%")