class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo 
        self.velocidade = 0
    
    def acelerar(self):
        botao = int(input("Clique 1 para acelerar e 0 para sair do modo de acelerar: "))
        while botao != 0:
            botao = int(input("Clique 1 para acelerar e 0 para sair do modo de acelerar: "))
            self.velocidade += 1
            self.exibir()
        self.menu()
    
    def frear(self):
        botao = int(input("Clique 1 para frear e 0 para sair do modo de frear: "))
        while botao != 0:
            botao = int(input("Clique 1 para frear e 0 para sair do modo de frear: "))
            self.velocidade -= 1
            self.exibir()
            if self.velocidade <= 0:
                self.acelerar()
        self.menu()
    
    def exibir(self):
        print(self.marca," - ",self.modelo," | Velocidade: ",self.velocidade," km/h")
    
    def menu(self):
        while True: 
            print("1 - Acelerar")
            print("2 - Frear")
            print("0 - Sair")
            op = int(input("Escolha a opção: "))
            if op == 1:
                self.acelerar()
            elif op == 2:
                self.frear()
            elif op == 0:
                break
            else:
                print("Opção errada!")
                self.menu()

carro1 = Carro("Gol", "Volkswagen")
carro1.menu()
