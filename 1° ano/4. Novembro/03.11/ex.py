matriz = []

for i in range(2):
    linha = []
    for j in range(2):
        valor = int(input(f"Digite o valor [{i},{j}]: "))
        linha.append(valor)
    matriz.append(linha)

print(matriz)
