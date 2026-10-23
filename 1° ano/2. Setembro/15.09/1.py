v=[]
cont=0
menor=int(input("Digite um número: "))
for i in range(14):
    num = int(input("Digite um número: "))
    v.append(num)
    if num < menor:
        menor = num
for i in range(15):
    if v[i] == menor:
        cont += 1
print("O menor número é", menor,"números iguais a ele:", cont)