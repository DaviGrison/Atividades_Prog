#6. Faça um programa em Python que leia valores e os coloque em dois vetores v1 e v2 (duas listas), cada vetor vai ter 5 valores não repetidos (pode ter valores repetidos entre os vetores). A seguir o programa vai criar um terceiro vetor, v3, que vai conter o resultado da intersecção de valores de v1 e v2. Ou seja, v3 vai conter apenas os valores (sem repetição) que estão em v1 e também estão em v2.

v1 = []
v2 = []
for i in range(5):
    num = int(input("Digite um número para o vetor 1: "))
    while num in v1:
        print("Número repetido! Tente novamente.")
        num = int(input("Digite um número para o vetor 1: "))
    v1.append(num)
for i in range(5):
    num = int(input("Digite um número para o vetor 2: "))
    while num in v2:
        print("Número repetido! Tente novamente.")
        num = int(input("Digite um número para o vetor 2: "))
    v2.append(num)
v3 = []
for i in range(5):
    if v1[i] in v2 and v1[i] not in v3:
        v3.append(v1[i])
print("Valores repetidos: ", v3)