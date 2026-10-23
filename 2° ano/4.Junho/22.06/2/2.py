#Escreva um script que peça ao usuário o nome de 5 produtos e seus respectivos preços. Salve esses dados em um arquivo compras.txt no formato: Produto: Preço.
import os

lista_produtos = []

for i in range(4):
    produto = input("Digite o seu produto: ")
    while True:
        try:
            preco = float(input("Digite o valor: "))
            break
        except ValueError:
            print("Digite o preço como 0.00, e não 0,00")
    
    produto = {
        "produto": produto,
        "preco": preco
    }
    lista_produtos.append(produto)

caminho_arquivo = os.path.join(os.path.dirname(__file__), "compras.txt")
with open(caminho_arquivo, "w", encoding="utf-8") as arq:
    for item in lista_produtos:
        arq.write(f"{item['produto']}: {item['preco']}\n")


