try:
    nome_origem = input("Digite o nome de um arquivo de origem: ")
    nome_destino = input("Digite o nome de um arquivo de destino: ")
    with open(nome_origem, "r", encoding="utf-8") as arq:
            nomes = arq.read()
    try:
        with open(nome_destino, "w", encoding="utf-8") as arq:
            arq.write(nomes)
    except ValueError:
         print("Valor errado")
except FileNotFoundError:
    print("Arquivo não encontrado.")