class Registro:
    def __init__ (self):
        self.caminho = "ocorrencias.txt"

    def adicionar_registro(self):
        texto = input("Digite uma ocorrência: ")
        try:
            with open (self.caminho, "a", encoding="utf-8") as arq:
                arq.write(texto + "\n")
        except PermissionError:
            print("Voce não tem permissão.")
        except OSError:
            print("Ocorreu um erro ao gravar o arquivo")
    
    def ler_registros(self):
        try:
            with open (self.caminho, "r", encoding="utf-8") as arq:
                lista = arq.readlines()
                for i, linha in lista(lista, start=1):
                    print(f"{i}. {linha.strip()}")

        except FileNotFoundError:
            print("Arquivo não encontrado")
    
    def menu(self):
       while True: 
            print("Selecione uma das opções")
            print("1 - Adicionar Registro")
            print("2 - Ler registros")
            print("3 - Sair")
            try:
                op = int(input("Digite uma opção: "))
                if op == 1:
                    self.adicionar_registro()
                elif op == 2:
                    self.ler_registros()
                elif op == 3:
                    break
            except ValueError:
                print("Valor errado")

registro = Registro()
registro.menu()