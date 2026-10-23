class Estoque:
    def __init__ (self, produto, quantidade, preco):
        self.produto = produto
        self.quantidade = quantidade
        self.preco = preco

    def adicionar_produto(self):
        self.produto = input("Digite o produto: ")
        self.quantidade = input("Digite a quantidade: ")
        self.preco = input("Digite o preço: ")
        self.caminho = {
            "produto": self.produto,
            "quantidade": self.quantidade,
            "preco": self.preco
        }
        with open("estoque.txt", "a", encoding="utf-8") as arq:
            for cam in self.caminho:
                arq.write(f"")