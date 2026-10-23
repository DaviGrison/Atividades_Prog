class Veiculo:
    def __init__(self, fabricante, modelo):
        self.fabricante = fabricante
        self.modelo = modelo
        self.__numero_registro = None 
    
    def movimentar(self):
        print("Sou um veículo e me desloco")
    
    def get_fabricante_modelo(self):
        print(f'Modelo: {self.modelo}, Fabricante: {self.fabricante}')
    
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

meu_veiculo = Veiculo('GM', 'Cadillac Escalade')
meu_carro = Carro('Volkswagen', 'Polo')
meu_carro.movimentar()
meu_carro.get_fabricante_modelo()

moto = Motocicleta('Harley Davidson', 'Nightster Special')
moto.movimentar()
moto.get_fabricante_modelo()