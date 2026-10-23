class Veiculo:
    def __init__(self, fabricante, modelo):
        self.__fabricante = fabricante
        self.__modelo = modelo
        self.__numero_registro = None  # Atributo privado

    def get_fabricante(self):
        return self.__fabricante 

    def get_modelo(self):
        return self.__modelo

    def set_fabricante(self,valor):
        self.__fabricante = valor
    
    def set_modelo(self, valor):
        self.__modelo = valor
        
    def movimentar(self):
        print("Sou um veículo e me desloco")

    def get_fabricante_modelo(self):
        print(f'Modelo: {self.__modelo}, Fabricante: {self.__fabricante}')

    def set_num_registro(self, registro):
        self.__numero_registro = registro

    def get_num_registro(self):
        return self.__numero_registro

class Carro(Veiculo):
    def movimentar(self):
        print(f'Sou um carro e ando pelas ruas')

class Motocicleta(Veiculo):
    def movimentar(self):
        print(f'Corro muito')

class Aviao(Veiculo):
    def __init__(self, fabricante, modelo, categoria):
        super().__init__(fabricante, modelo)  # Herda atributos de Veiculo
        self.__cat = categoria
    
    def get_categoria(self):
        return self.__cat
    
    def movimentar(self):
        print(f'Eu voo alto')

if __name__=='__main__':
    # Instanciando e testando os objetos
    meu_veiculo = Veiculo('GM', 'Cadillac Escalade')
    meu_carro = Carro('Volkswagen', 'Polo')
    meu_carro.movimentar()
    meu_carro.get_fabricante_modelo()
    
    moto = Motocicleta('Harley Davidson', 'Nightster Special')
    moto.movimentar()
    moto.get_fabricante_modelo()
    
    meu_aviao = Aviao("Boeing", "747", "Comercial")
    meu_aviao.movimentar() # Saída: Eu voo alto
    meu_aviao.get_fabricante_modelo()
    print(f'Catergoria: {meu_aviao.get_categoria()}')