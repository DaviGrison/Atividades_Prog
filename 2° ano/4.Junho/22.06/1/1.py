#Crie um programa que solicite ao usuário uma mensagem e a salve em um arquivo chamado log.txt. Cada nova mensagem deve ser adicionada ao final do arquivo, sem apagar o conteúdo anterior.

while True:
    mensagem = input("Digite uma mensagem (Digite 0 para parar): ")
    if mensagem == "0":
        break
    with open("dados.txt", "a", encoding="utf-8") as arq:
        arq.write(mensagem + "\n")
