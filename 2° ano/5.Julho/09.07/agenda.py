class Agenda:
    def __init__(self, nome, telefone, email):
        self.nome = nome
        self.telefone = telefone
        self.email = email

    def adicionar_contato(self):
        self.nome = input("Digite seu nome: ").strip()
        # valido se o telefone foi escrito certo
        try:
            self.telefone = int(input("Digite o número do telefone: "))
        except ValueError:
            print("Tipo de escrita errada")
            return
        self.email = input("Digite seu email: ").strip()
        #aqui eu abro o arquivo e testo depois se já existe a tarefa ou não
        try:
            with open("agenda.txt", "r", encoding="utf-8") as arq:
                contatos = arq.readlines()
        except FileNotFoundError:
            contatos = []

        ja_existe = False

        for linha in contatos:
            if linha.strip():
                nome_salvo = linha.strip().split(";")[0]
                if nome_salvo.lower() == self.nome.lower():
                    ja_existe = True
                    break

        if ja_existe:
            print("Esse contato já existe no arquivo.")
        else:
            with open("agenda.txt", "a", encoding="utf-8") as arq:
                arq.write(f"{self.nome};{self.telefone};{self.email}\n")
            print("Contato adicionado com sucesso!")

    def listar_contatos(self):
        try:
            with open("agenda.txt", "r", encoding="utf-8") as arq:
                linhas = arq.readlines()
        except FileNotFoundError:
            print("Agenda vazia.")
            return

        contatos = [linha.strip() for linha in linhas if linha.strip()]

        if not contatos:
            print("Agenda vazia.")
            return

        for i, linha in enumerate(contatos, start=1):
            nome, telefone, email = linha.split(";")
            print(f"{i}. Nome: {nome} | Telefone: {telefone} | Email: {email}")
    
    def buscar_contato(self):
        termo = input("Digite o nome que deseja buscar: ").strip().lower()

        try:
            with open("agenda.txt", "r", encoding="utf-8") as arq:
                linhas = arq.readlines()
        except FileNotFoundError:
            print("Agenda vazia.")
            return

        contatos_encontrados = []

        for linha in linhas:
            if linha.strip():
                nome, telefone, email = linha.strip().split(";")
                if termo in nome.lower():
                    contatos_encontrados.append((nome, telefone, email))

        if not contatos_encontrados:
            print("Nenhum contato encontrado.")
            return

        for i, (nome, telefone, email) in enumerate(contatos_encontrados, start=1):
            print(f"{i}. Nome: {nome} | Telefone: {telefone} | Email: {email}")


def menu():

    while True:
        print("\n=== MENU ===")
        print("1 Adicionar")
        print("2 Listar")
        print("3 Buscar")
        print("4 Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            agenda.adicionar_contato()
        elif opcao == "2":
            agenda.listar_contatos()
        elif opcao == "3":
            agenda.buscar_contato()
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")


agenda = Agenda()
agenda.menu()