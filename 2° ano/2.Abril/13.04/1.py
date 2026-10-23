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
    

