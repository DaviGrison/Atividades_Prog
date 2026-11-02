import string


class ClassificadorSentimento:
    def __init__(self):
        self.positiva = ['feliz', 'alegre', 'gosto', 'legal', 'bonito']
        self.negativa = ['triste', 'chato', 'ruim', 'feio', 'problema']

    def _limpar_texto(self, texto):
        texto = texto.strip().lower()
        texto = texto.translate(str.maketrans("", "", string.punctuation))
        return texto.split()

    def classificar(self, texto):
        tokens = self._limpar_texto(texto)

        positivos = 0
        negativos = 0

        for token in tokens:
            if token in self.positiva:
                positivos += 1
            elif token in self.negativa:
                negativos += 1

        escore = positivos - negativos
        if escore > 0:
            classificacao = "Positivo"
        elif escore < 0:
            classificacao = "Negativo"
        elif escore == 0:
            classificacao = "Neutro"

        dic = {
            'positivos': positivos,
            'negativos': negativos,
            'escore': escore,
            'classificacao': classificacao
        }

        return dic

    def executar(self):
        texto = input("Digite um texto: ")
        print(texto, "->", self.classificar(texto))
        return texto


if __name__ == "__main__":
    clf = ClassificadorSentimento()
    clf.executar()