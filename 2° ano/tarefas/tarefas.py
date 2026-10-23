from datetime import date, datetime

class Tarefa:
    def __init__(self,nome,categoria,prioridade,data):
        #atribuindo valores
        self._nome = nome 
        self.categoria = categoria
        self.prioridade = prioridade
        self._data = data
        dia, mes, ano = map(int, data.split('/'))
        self.data_tarefa = date(ano,mes,dia) 
    
    def calcular_status(self):
        #calculo para saber se está atrasado ou não 
        hoje = date.today()
        dias = (self.data_tarefa - hoje).days
        
        if dias < 0:
            status = "ATRASADA"
        elif dias == 0:
            status = "HOJE"
        else:
            status = f"FALTAM {dias} dias"
        return status
    
    #getter e setter nome
    @property
    def nome(self):
        return self._nome.title()
    @nome.setter
    def nome(self,value):
        self._nome = value
    
    # getter e setter da data
    @property
    def data(self):
        return self._data
    @data.setter
    def data(self,value):
        self._data = value
    
    def exibir(self):
        print(f"Nome: {self._nome.title()}, Categoria: {self.categoria}, Prioridade: {self.prioridade}, Data: {self._data}, Status: {self.calcular_status()}")

class Sistema:
    def __init__(self):
        #inicio só o vetor
        self.tarefas = []

    def adicionar_tarefa(self):
        try:
            nome = input("Nome da tarefa: ")
            data = input("Data (dd/mm/aa): ")
            data_obj = datetime.strptime(data, "%d/%m/%Y").date()
            cat_prioridade = {1: "Menos urgente", 2: "Média", 3: "Urgente"}
            prioridade = cat_prioridade.get(int(input("Prioridade: 1-Menos urgente 2-Média 3-Urgente: ")))
            cat_map = {1: "Escolar", 2: "Pessoal", 3: "Trabalho"}
            categoria = cat_map.get(int(input("Categoria: 1-Escolar 2-Pessoal 3-Trabalho: ")))
        
            #atribuo que a tarefa é igual a classe tarefa
            tarefa = Tarefa(nome.title(), categoria, prioridade, data)
            self.tarefas.append(tarefa)
            print("Tarefa adicionada")
        except TypeError:
            print("Digite valores válidos de data")
        except ValueError:
            print("Digite uma opção válida")
    
    def remover_tarefa(self):
        self.listar_tarefas()
        nome_remover = input("Digite o nome da tarefa a remover: ").strip()
        removida = False

        for tarefa in self.tarefas:
            if tarefa.nome.lower() == nome_remover.lower():
                self.tarefas.remove(tarefa)
                print("Tarefa removida.")
                removida = True
                break

        if not removida:
            print("Tarefa não encontrada.")
    
    def listar_tarefas(self):
        if not self.tarefas:
            print("Nenhuma tarefa cadastrada.")
            return
        for tarefa in self.tarefas:
            tarefa.exibir()
    
    def urgentes(self):
        self.urgente = []
        for tarefa in self.tarefas:
            if tarefa.prioridade == "Urgente":
                self.urgente.append(tarefa)
        if not self.urgente:
            print("Nenhuma tarefa urgente.")
            return
        for tarefa in self.urgente:
            tarefa.exibir()

    def menu(self):
        while True:
            print("""
                    1 - Adicionar
                    2 - Listar
                    3 - Urgentes
                    4 - Remover
                    5 - Salvar tarefas
                    6 - Importar
                    7 - Sair
                    """)
            try:
                op = int(input("Escolha: "))
                if op == 1:
                    self.adicionar_tarefa()
                elif op == 2:
                    self.listar_tarefas()
                elif op == 3:
                    self.urgentes()
                elif op == 4:
                    self.remover_tarefa()
                elif op == 5:
                    self.salvar_tarefas()
                elif op == 6:
                    self.ler_arquivo()
                elif op == 7:
                    break
                else:
                    print("Opção inválida")
            except ValueError:
                print("Digite um número válido")
    
    def salvar_tarefas(self):
        if len(self.tarefas) == 0:
            print("Nenhuma tarefa para salvar.")
            return
        with open("tarefas.txt", "w", encoding="utf-8") as arq:
            for tarefa in self.tarefas:
                arq.write(f"{tarefa.nome},{tarefa.categoria},{tarefa.prioridade},{tarefa.data}\n")
        print("Tarefas salvas em tarefas.txt!!!")
    
    def ler_arquivo(self):
        try:
            with open("tarefa.txt", "r", encoding="utf-8") as arq:
                for linha in arq:
                    conteudo = [item.strip() for item in linha.strip().split(",")]
                    if len(conteudo) == 3:
                        nome, prioridade, data = conteudo
                    elif len(conteudo) == 4:
                        nome = conteudo[0]
                        prioridade = conteudo[2]
                        data = conteudo[3]
                    else:
                        continue
                    try:
                        tarefa = Tarefa(nome.title(), 'migrado', prioridade, data)
                        self.tarefas.append(tarefa)
                    except ValueError:
                        continue
        except FileNotFoundError:
            print("Arquivo tarefa.txt não encontrado.")
            

sistema = Sistema()
sistema.menu()
