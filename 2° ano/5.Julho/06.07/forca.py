import random

class JogoDaForca:
    def __init__(self):
        self.palavras = self.ler_arquivo()
        self.palavra_sorteada = random.choice(self.palavras)
        self.letras_descobertas = ['_'] * len(self.palavra_sorteada)
        self.erros = 0
        self.max_erros = 6

    def ler_arquivo(self):
        self.palavras = []
        with open("forca.txt", "r", encoding="utf-8") as arq:
            linhas = arq.readlines()
            for linha in linhas:
                try:
                    linha = linha.strip()
                    if linha:
                        self.palavras.append(linha)
                except ValueError:
                    print("Leitura errado")
        return self.palavras
    def mostrar_estado(self):
        print(' '.join(self.letras_descobertas))

    def tentar_letra(self, letra):
        encontrou = False

        for i, letra_da_palavra in enumerate(self.palavra_sorteada):
            if letra == letra_da_palavra:
                self.letras_descobertas[i] = letra
                encontrou = True

        if not encontrou:
            self.erros += 1
            self.mostrar_forca()

    def mostrar_forca(self):
        if self.erros == 1:
            print("---!---\n   o")
        elif self.erros == 2:
            print("---!---\n   o\n   |")
        elif self.erros == 3:
            print("---!---\n   o\n  /|")
        elif self.erros == 4:
            print("---!---\n   o\n  /|\\")
        elif self.erros == 5:
            print("---!---\n   o\n  /|\\\n  /")
        elif self.erros == 6:
            print("---!---\n   o\n  /|\\\n  / \\")

    def venceu(self):
        return '_' not in self.letras_descobertas

    def perdeu(self):
        return self.erros >= self.max_erros

    def jogar(self):
        while not self.venceu() and not self.perdeu():
            self.mostrar_estado()
            letra = input("Digite uma letra: ").lower()
            self.tentar_letra(letra)

        if self.venceu():
            print("Você venceu!")
        else:
            print("Você perdeu!")

jogo = JogoDaForca()
jogo.jogar()
