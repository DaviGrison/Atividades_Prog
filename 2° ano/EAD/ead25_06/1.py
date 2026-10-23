import os

caminho_arquivo = os.path.join(os.path.dirname(__file__), "vendas.txt")
caminho_saida = os.path.join(os.path.dirname(__file__), "relatorio_financeiro.txt")


with open(caminho_arquivo, "r", encoding="utf-8") as arq:
    lista = arq.readlines()

soma_precos = 0
gastos_pessoas = {}

for linha in lista:
    partes = linha.split(",")
    nome = partes[0].strip()
    preco = float(partes[3].strip())
    
    if nome in gastos_pessoas:
        gastos_pessoas[nome] += preco
    else:
        gastos_pessoas[nome] = preco
    
    soma_precos += preco

with open(caminho_saida, "w", encoding="utf-8") as arq:
    for nome, total in gastos_pessoas.items():
        arq.write(f"{nome} R${total}\n")
    
    arq.write(f"{'TOTAL'} R${soma_precos}\n")
    


