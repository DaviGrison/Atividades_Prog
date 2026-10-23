from datetime import date

class Pessoa:
    def __init__(self, nome, data_nascimento):
        #atributos privados
        self._nome = None
        self._data_nascimento = None

        # uso dos setters
        self.nome = nome
        self.data_nascimento = data_nascimento
    
    # Getter e Setter nome
    @property
    def nome(self):
        return self._nome.title()

    @nome.setter
    def nome(self,value): 
        self._nome = value
    
    # Getter e Setter data_nascimento
    @property
    def data_nascimento(self):
        return self._data_nascimento
    
    @data_nascimento.setter
    def data_nascimento(self, value):
        if not isinstance(value, date):
            raise ValueError("data_nascimento deve ser date")
        self._data_nascimento = value
    
    def dias_vividos(self):
        return (date.today() - self._data_nascimento).days
    
    def idade_em_anos(self):
        return self.dias_vividos() // 365
    
    def diferenca_dias(self, pessoa):
        diferenca = self.dias_vividos() - pessoa.dias_vividos()
        if diferenca < 0:
            diferenca = diferenca * -1
        return diferenca

    def mais_velha(self, pessoa):
        if self._data_nascimento < pessoa._data_nascimento:
            return self
        elif pessoa._data_nascimento < self._data_nascimento:
            return pessoa
        else:
            return None #pra dizer que é a mesma idade
# 1- Instancie duas pessoas
pessoa1 = Pessoa("Davi", date(2009,2,11))
pessoa2 = Pessoa("João", date(2009,9,13))

print(f"Nome: {pessoa1.nome}   Nascimento: {pessoa1.data_nascimento} Idade: {pessoa1.idade_em_anos()} anos")
print(f"Nome: {pessoa2.nome}   Nascimento: {pessoa2.data_nascimento} Idade: {pessoa2.idade_em_anos()} anos")

# 2- crie um método para mostrar a quantidade de dias que há de diferença entre elas
diferenca = pessoa1.diferenca_dias(pessoa2)
print(f"\nDiferença de dias: {diferenca} dias")

# 3- mostre qual é a mais velha
mais_velha = pessoa1.mais_velha(pessoa2)
if mais_velha:
    print(f"A mais velha é: {mais_velha.nome}")
else:
    print("Mesma idade.")

# 4- altere o nome delas.
pessoa1.nome = "angela todescatto"
pessoa2.nome = "augusto gobbi"
print(f'Pessoa 1: {pessoa1.nome}')
print(f'Pesosa 2: {pessoa2.nome}')