class ItemCardapio:
    # inicio nome, preço, atributos que todos vão precisar
    def __init__(self, nome, preco):
        self.nome  = nome
        self.preco = preco

    #def descrição que mostra nome e preço
    def descricao(self):
        return f"{self.nome} - R$ {self.preco:.2f}"

class Lanche(ItemCardapio):
    #inicio com super o nome e preço, trazendo os valores da classe pai
    def __init__(self, nome, preco, ingredientes):
        super().__init__(nome, preco)
        self.ingredientes = ingredientes
    #coloco ingredientes 
    def descricao(self):
        base = super().descricao()
        return f"{base} Ingredientes: {self.ingredientes}"
    
class Bebida(ItemCardapio):
    #só troco ingredientes por tamanho_ml
    def __init__(self, nome, preco, tamanho_ml):
        super().__init__(nome, preco)
        self.tamanho_ml = tamanho_ml
    def descricao(self):
        base = super().descricao()
        return f"{base} Tamanho (ml): {self.tamanho_ml} ml"

class Sobremesa(ItemCardapio):
    #mesma coisa que nos outros
    def __init__(self, nome, preco, calorias):
        super().__init__(nome, preco)
        self.calorias = calorias
    def descricao(self):
        base = super().descricao()
        return f"{base} Calorias: {self.calorias}"

#objetos 
lanche = Lanche("X Salada", 35.67, ["Burguer", "Pão", "Queijo", "Bacon"])
bebida = Bebida("Coca cola", 8.00, 350)
sobremesa = Sobremesa("Sagu", 5.00, 200)
#printo a descrição de cada u
print(lanche.descricao())
print(bebida.descricao())
print(sobremesa.descricao())

#somo o total de cada uma e printo
total = lanche.preco + bebida.preco + sobremesa.preco
print(f'Total: R${total}')