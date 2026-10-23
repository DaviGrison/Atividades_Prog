v=[]
cont=0
while cont<10:
    n=int(input("numero: "))
    if n>=10 and n<=20:
        cont=cont+1
        v.append(n)
for i in range(9,-1,-1):
    print(v[i])