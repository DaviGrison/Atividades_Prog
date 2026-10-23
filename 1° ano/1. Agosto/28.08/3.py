v=[]
cont=0
for i in range(10):
    n=int(input("numero: "))
    v.append(n)
n=int(input("numero selecionado: "))
for i in range(10):
    if v[i]==n:
        cont=cont+1
print("o numero",n,"aparece",cont,"vezes")
