class Conversao:
    def __init__(self, texto=""):
        self.texto = texto

    def pedir_numero(self):
        lista = []
        codigos = []
        while True:
            self.texto = input("Digite o valor de orçamentos (Digite 'sair' quando desejar encerrar)")
            if self.texto.lower() == "sair":
                for letra in self.texto:
                    codigos.append(ord(letra))
                print(codigos)
                break
            else:
                texto_convertido = float(self.texto)
                lista.append(texto_convertido)
        print('Números: ', lista)
            

conversao = Conversao()
conversao.pedir_numero()
        