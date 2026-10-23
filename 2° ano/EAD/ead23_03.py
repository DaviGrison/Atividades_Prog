class Carrinho:
    def __init__(self):
        self.itens = []
        self.total = 0.0

    def adicionar_produto(self):
        nome = input("Nome do produto: ")
        preco = float(input("Preço: "))
        self.itens.append({"nome": nome, "preco": preco})
        self.total += preco
        print(f"Produto {nome} adicionado. Total: R$ {self.total:.2f}")
    
    def finalizar(self):
        print("Compra finalizada!")
        self.mostrar_resumo()
    
    def limpar(self):
        self.itens.clear()
        self.total = 0.0
        print("Carrinho limpo")

    def mostrar_resumo(self):
        print("Itens no carrinho: ")
        for item in self.itens:
            print(self.itens)
        print(f"Total: R$ {self.total:.2f}")
    
    def menu(self):
        while True:
            print("1: Adicionar produto")
            print("2: Finalizar")
            print("3: Limpar")
            print("4 - Sair")
            op=int(input("Escolha uma opção: "))
            if op == 1:
                self.adicionar_produto()
            elif op == 2:
                self.finalizar()
            elif op == 3:
                self.limpar()
            elif op == 4:
                break
            else:
                print("Opção inválida")

carrinho = Carrinho()
carrinho.menu()