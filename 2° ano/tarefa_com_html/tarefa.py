from datetime import date
from flask import Flask 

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
        nome = input("Nome da tarefa: ")
        data = input("Data (dd/mm/aa): ")
        cat_prioridade = {1: "Menos urgente", 2: "Média", 3: "Urgente"}
        prioridade = cat_prioridade.get(int(input("Prioridade: 1-Menos urgente 2-Média 3-Urgente: ")), "Desconhecida")
        cat_map = {1: "Escolar", 2: "Pessoal", 3: "Trabalho"}
        categoria = cat_map.get(int(input("Categoria: 1-Escolar 2-Pessoal 3-Trabalho: ")), "Desconhecida")
        
        #atribuo que a tarefa é igual a classe tarefa
        tarefa = Tarefa(nome.title(), categoria, prioridade, data)
        self.tarefas.append(tarefa)
        print("Tarefa adicionada")
    
    def remover_tarefa(self):
        self.listar_tarefas()
        nome_remover = input("Digite o nome da tarefa a remover: ")
        for tarefa in self.tarefas:
            if tarefa.nome == nome_remover:
                self.tarefas.remove(tarefa)
                print("Tarefa removida.")
    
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
                6 - Sair
                """)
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
                break
            else: 
                print("Opção inválida")
    
    def salvar_tarefas(self):
        #prof não deu tempo de fazer dar certo
        if len(self.tarefas) == 0:
            print("Nenhuma tarefa para salvar.")
            return
        arquivo = open("tarefas.txt", "w", encoding="utf-8")

        for t in self.tarefas:
            linha = self.tarefas
            arquivo.write(self.tarefas)
        arquivo.close()
        print("Tarefas salvas em tarefas.txt!!!")

sistema = Sistema()
sistema.menu()
