class Tarefa:
    def __init__(self, descricao, duracao):
        #inicializo as váriaveis como atributos privados
        self.__descricao = descricao 
        self.__duracao = duracao

    #getter e setter da descrição e em seguida da duração
    @property 
    def descricao(self):
        return self.__descricao
    @descricao.setter
    def descricao(self, value):
        self.__descricao = value
    
    @property 
    def duracao(self):
        return self.__duracao
    @duracao.setter
    def duracao(self, value):
        self.__duracao = value
    
    # crio o atributo detalhe base para todos os outros
    def detalhes(self):
        return f' | {self.__descricao} | {self.__duracao} min'

class TarefaTrabalho(Tarefa):
    def __init__(self, descricao, duracao, projeto):
        super().__init__(descricao, duracao) # super pra puxar atributos da classe pai
        self.__projeto = projeto
    #getter e setter do atributo projeto
    @property 
    def projeto(self):
        return self.__projeto
    @projeto.setter
    def projeto(self, value):
        self.__projeto = value

    def detalhes(self):
        base = super().detalhes() # aqui faço um super do def detalhes da classe pai e retorno o mesmo def mas com o acrescimo do projeto
        return f'Trabalho: {base} | Projeto: {self.__projeto}'

class TarefaLazer(Tarefa):
    def __init__(self, descricao, duracao, hobby):
        super().__init__(descricao, duracao)
        self.__hobby = hobby
    @property 
    def hobby(self):
        return self.__hobby
    @hobby.setter
    def hobby(self, value):
        self.__hobby = value
    def detalhes(self):
        base = super().detalhes()
        return f'Lazer: {base} | Hobby: {self.__hobby}'

class TarefaUrgente(Tarefa):
    def __init__(self, descricao, duracao, prioridade):
        super().__init__(descricao, duracao)
        self.prioridade = prioridade
    def detalhes(self):
        base = super().detalhes()
        return f'Lazer: {base} | Prioridade: {self.prioridade}'

# instanciando os objetos
tarefatrabalho = TarefaTrabalho("Relatório Mensal", 120, "Gestão")
tarefalazer = TarefaLazer("Academia", 60, "Saúde")
tarefaurgente = TarefaUrgente("Pagar conta", 15, "ALTA")
tarefas = [tarefatrabalho, tarefalazer, tarefaurgente]

# for polimórfico. eu instancio que minha lista tarefas vai abrigar os 3 objetos e eu consigo chamar direto os detalhes e não preciso ficar escrevendo um monte de print e loops.
for t in tarefas:
    print(t.detalhes())

maior = max(tarefas, key=lambda t: t.duracao) #utilização do max e lambda que analisam qual das tarefas é a de maior duração 
print(f'\nTarefa mais longa: {maior.descricao}')
    

    
