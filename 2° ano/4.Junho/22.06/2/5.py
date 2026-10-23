import os

caminho_arquivo = os.path.join(os.path.dirname(__file__), "compras.txt")
with open(caminho_arquivo, "r", encoding="utf-8") as arq:
    lista = arq.readlines()

soma_precos = 0
for linha in lista:
    partes = linha.split(": ")
    preco = float(partes[1].strip())
    soma_precos += preco

print(f"Soma total dos preços: R${soma_precos}")