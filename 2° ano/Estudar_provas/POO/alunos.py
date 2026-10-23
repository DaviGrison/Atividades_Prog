class Aluno:
    def __init__(self,nome,matricula):
        self.nome = nome
        self.matricula = matricula
    
    def exibir(self):
        print(self.nome," - Matrícula: ",self.matricula)

class Curso:
    def __init__(self):
        self.curso = "Pygame"
        self.alunos = []
    
    def adicionar_alunos(self):
        nome = input("Digite seu nome: ")
        matricula = input("Digite sua matrícula: ")
        self.alunos.append({"nome": nome, "matricula": matricula})
        print("Aluno adicionado")

    def remover_alunos(self):
        matricula = input("Digite a matrícula do aluno a remover: ")
        antes = len(self.alunos)
        self.alunos = [a for a in self.alunos if a["matricula"] != matricula]

        if len(self.alunos) < antes:
            print("Aluno removido")
        else:
            print("Matrícula não encontrada")

    def listar_alunos(self):
        if not self.alunos:
            print("Nenhum aluno cadastrado")
            return

        for aluno in self.alunos:
            print(aluno["nome"], "-", aluno["matricula"])

    def menu(self):
        while True:
            print("1 - Adicionar alunos")
            print("2 - Remover alunos")
            print("3 - Listar alunos")
            print("4 - Sair")
            op=int(input("Escolha uma opção: "))
            if op == 1:
                self.adicionar_alunos()
            elif op == 2:
                self.remover_alunos()
            elif op == 3:
                self.listar_alunos()
            elif op == 4:
                break
            else:
                print("Opção inválida")

curso = Curso()
curso.menu()