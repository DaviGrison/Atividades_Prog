import customtkinter as ctk
import math, sqlite3, string, unicodedata
from datetime import date, datetime

class Tarefa():
    def __init__(self, id, nome, categoria, prioridade_manual, data_entrega, score_ia=0.0):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.prioridade_manual = prioridade_manual
        self.data_entrega = data_entrega
        self.score_ia = score_ia

    def dias_restantes(self, data_atual=None):
        if data_atual is None:
            data_atual = date.today()
        return (self.data_entrega - data_atual).days

class PriorizarIA:
    def __init__(self, vida_dias=7, peso_tempo=0.5, peso_densidade=0.2, peso_prioridade=0.3, prioridade_max=5):
        if not math.isclose(peso_tempo + peso_densidade + peso_prioridade, 1.0):
            raise ValueError("Tem que ser 1")

        self.vida_dias = vida_dias
        self.peso_tempo = peso_tempo
        self.peso_densidade = peso_densidade
        self.peso_prioridade = peso_prioridade
        self.prioridade_max = prioridade_max

        termos = ['bug', 'falha', 'seguranca', 'vulnerabilidade', 'urgente']
        self.termos_criticos(self.normalizar(t) for t in termos)

    def normalizar(self, texto):
        texto = texto.strip().lower()
        texto = unicodedata.normalize('NFD', texto)
        texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
        texto = texto.translate(str.maketrans('', '', string.punctuation))
        return texto

    def limpar_texto(self, texto):
        return self.normalizar(texto).split()

    def calcular_densidade(self, texto):
        tokens = self.limpar_texto(texto)
        if not tokens:
            return 0.0

        criticos = 0
        for token in tokens:
            for termo in self.termos_criticos:
                if token.startswith(termo):
                    criticos += 1
                    break
        return criticos / len(tokens)
        