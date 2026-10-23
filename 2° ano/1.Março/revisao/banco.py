class Conta:
    def __init__(self,saldo,titular):
        self.saldo = saldo
        self.titular = titular
    
    def exibir(self):
        print(self.titular, " - ", self.saldo)

class Banco:
    def __init__(self):
        self.conta = Conta(1000, "Davi")
    def depositar(self):
        deposita = float(input("Digite o valor a ser depositado: "))
        self.conta.saldo += deposita
        print("Dinheiro depositado!")

    def sacar(self):
        saca = float(input("Digite o valor a ser sacado"))
        self.conta.saldo -= saca
        print("Dinheiro sacado!")
    
    def menu(self):
        while True:
            print("1: Conta")
            print("2: Depositar")
            print("3: Sacar")
            print("4: Sair")
            op=int(input("Escolha uma opção: "))
            if op == 1:
                self.conta.exibir()
            elif op == 2:
                self.depositar()
            elif op == 3:
                self.sacar()
            elif op == 4:
                break
            else:
                print("Opção inválida")

banco = Banco()
banco.menu()


        


