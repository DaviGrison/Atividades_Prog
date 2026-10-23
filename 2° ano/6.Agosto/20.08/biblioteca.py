def cadastrar_livro(caminho, titulo, autor):
    with open(caminho, "a", encoding="utf-8") as arq:
        arq.write(f"{titulo};{autor};nao\n")
    print("Livro adicionado!")

def listar_livros(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as arq:
            linhas = arq.readlines()
        if not linhas:
            print("Não há livros")
            return
        print("--- LIVROS ---")
        for i, linha in enumerate(linhas, start=1):
            titulo, autor, emprestado = linha.strip().split(";")
            situacao = "Emprestado" if emprestado == "sim" else "Disponível"
            print(f"{i}. {titulo} | {autor} | {situacao}")
    except FileNotFoundError:
        print("Arquivo não encontrado")
        return

def emprestar_livro(caminho, titulo):
    try:
        with open(caminho, "r", encoding="utf-8") as arq:
            linhas = arq.readlines()
    except FileNotFoundError:
        print("Arquivo não encontrado")
        return
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        t, autor, emprestado = linha.strip().split(";")
        if t == titulo:
            encontrado = True
            if emprestado == "sim":
                print("Livro já emprestado")
                return
            emprestado = "sim"
            print("Empréstimo realizado!")
        novas_linhas.append(f"{t};{autor};{emprestado}\n")

    if not encontrado:
        print("Título não encontrado")
        return
    with open(caminho, "w", encoding="utf-8") as arq:
        arq.writelines(novas_linhas)

def devolver_livro(caminho, titulo):
    try:
        with open(caminho, "r", encoding="utf-8") as arq:
            linhas = arq.readlines()
    except FileNotFoundError:
        print("Arquivo não encontrado")
        return
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        t, autor, emprestado = linha.strip().split(";")
        if t == titulo:
            encontrado = True
            if emprestado == "nao":
                print("Este livro não foi emprestado")
                return
            emprestado = "nao"
            print("Devolução realizada!")
        novas_linhas.append(f"{t};{autor};{emprestado}\n")

    if not encontrado:
        print("Título não encontrado")
        return
    with open(caminho, "w", encoding="utf-8") as arq:
        arq.writelines(novas_linhas)

def menu():
    caminho = "biblioteca.txt"
    while True:
        try:
            print("1 - Cadastrar livros")
            print("2 - Listar livros")
            print("3 - Emprestar livros")
            print("4 - Devolver livro")
            print("5 - Sair")
            op = int(input("Digite sua opção: "))
            if op == 1:
                titulo = input("Título do livro: ")
                autor = input("Autor do livro: ")
                cadastrar_livro(caminho, titulo, autor)
            elif op == 2:
                listar_livros(caminho)
            elif op == 3:
                titulo = input("Título do livro: ")
                emprestar_livro(caminho, titulo)
            elif op == 4:
                titulo = input("Título do livro: ")
                devolver_livro(caminho, titulo)
            elif op == 5:
                break
            else:
                print("Valor errado. Tente novamente")
        except ValueError:
            print("Valor errado. É para digitar o número")

if __name__ == "__main__":
    menu()