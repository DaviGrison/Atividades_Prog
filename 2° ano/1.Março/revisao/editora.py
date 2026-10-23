class Editora:
    def __init__(self,titulo,autor,ano,frase):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.frase = frase

    def exibir(self):
        print(self.titulo,"-",self.autor,"-",self.ano,"-",self.frase)
    

l1 = Editora("O pequeno principe","joaozinho","2067","Esse cara é pequeninho")

l1.exibir()



    
