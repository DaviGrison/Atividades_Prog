try:
    with open("config.txt", "r", encoding="utf-8") as arq:
        conteudo = arq.read()
        print(conteudo)
except FileNotFoundError:
    print("Arquivo de configuração não encontrado. Criando um padrão...")
    with open("config.txt", "w", encoding="utf-8") as arq:
        arq.write("tema=escuro")