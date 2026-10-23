class FormaGeometrica:
    #mensagem de erro para começar o programa
    def erro():
        print("Erro")
        return
class Triangulo(FormaGeometrica):    
    #nessa classe eu informo a base, altura e faço o cálculo e retorno o valor
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_triangulo(self):
        self.area_triangulo = (self.base * self.altura)/2
        return self.area_triangulo
class Circulo(FormaGeometrica):
    #nessa classe eu informo o raio e faço o cálculo e retorno o valor
    def __init__(self, raio):
        self.raio = raio
    def calcular_circulo(self):
        self.area_circulo = 3.14 * (self.raio * self.raio)
        return self.area_circulo
class Retangulo(FormaGeometrica):    
    #nessa classe eu informo a base, altura e faço o cálculo e retorno o valor
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_retangulo(self):
        self.area_retangulo = self.base * self.altura
        return self.area_retangulo
class Cubo(FormaGeometrica):
    #nessa classe eu informo a base e faço o cálculo e retorno o valor
    def __init__(self, base):
        self.base = base
    def calcular_cubo(self):
        self.area_cubo = self.base * self.base * self.base
        return self.area_cubo
class Esfera(FormaGeometrica):
    #nessa classe eu informo o raio e faço o cálculo e retorno o valor
    def __init__(self, raio):
        self.raio = raio
    def calcular_esfera(self):
        self.area_esfera = (4/3) * 3,14 * (self.raio * self.raio * self.raio)
        return self.area_esfera
class Piramide(FormaGeometrica):
    #nessa classe eu informo a base, altura e faço o cálculo e retorno o valor
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_piramide(self):
        self.area_triangulo = (self.base * self.altura)/3
        return self.area_triangulo

# atribui valores a todos e printei
triangulo = Triangulo(10, 5)
circulo = Circulo(5)
retangulo = Retangulo(10, 5)
cubo = Cubo(10, 5)
esfera = Esfera(5)
piramide = Piramide(10, 5)
print(f'Área do triângulo: {triangulo.calcular_triangulo()}')
print(f'Área do circulo: {circulo.calcular_circulo()}')
print(f'Área do retângulo: {retangulo.calcular_retangulo()}')
print(f'Volume do cubo: {cubo.calcular_cubo()}')
print(f'Volume da esfera: {esfera.calcular_esfera()}')
print(f'Volume da pirâmide: {piramide.calcular_piramide()}')
        

        
