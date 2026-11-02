import math
import sqlite3
import string
import unicodedata
from datetime import date, datetime

import customtkinter as ctk


class Tarefa:
    def __init__(self, id, nome, categoria, prioridade_manual,
                 data_entrega, score_ia=0.0):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.prioridade_manual = prioridade_manual
        self.data_entrega = data_entrega  # objeto datetime.date
        self.score_ia = score_ia

    def dias_restantes(self, data_atual=None):
        # Negativo quando a tarefa esta atrasada.
        if data_atual is None:
            data_atual = date.today()
        return (self.data_entrega - data_atual).days


class PriorizadorIA:
    def __init__(self, meia_vida_dias=7, peso_tempo=0.5,
                 peso_prioridade=0.3, peso_densidade=0.2,
                 prioridade_max=5):
        if not math.isclose(peso_tempo + peso_prioridade + peso_densidade, 1.0):
            raise ValueError("Os pesos precisam somar 1.")

        self.meia_vida_dias = meia_vida_dias
        self.peso_tempo = peso_tempo
        self.peso_prioridade = peso_prioridade
        self.peso_densidade = peso_densidade
        self.prioridade_max = prioridade_max

        termos = ['bug', 'falha', 'seguranca', 'vulnerabilidade', 'urgente']
        self.termos_criticos = [self._normalizar(t) for t in termos]

    def _normalizar(self, texto):
        texto = texto.strip().lower()
        texto = unicodedata.normalize('NFD', texto)
        texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
        texto = texto.translate(str.maketrans('', '', string.punctuation))
        return texto

    def _limpar_texto(self, texto):
        return self._normalizar(texto).split()

    def calcular_densidade(self, texto):
        tokens = self._limpar_texto(texto)
        if not tokens:
            return 0.0

        criticos = 0
        for token in tokens:
            for termo in self.termos_criticos:
                if token.startswith(termo):
                    criticos += 1
                    break

        return criticos / len(tokens)

    def calcular_urgencia_temporal(self, dias):
        dias = max(dias, 0)
        return math.exp(-math.log(2) * dias / self.meia_vida_dias)

    def _normalizar_prioridade(self, prioridade):
        prioridade = min(max(prioridade, 1), self.prioridade_max)
        return (prioridade - 1) / (self.prioridade_max - 1)

    def calcular_score(self, tarefa):
        urgencia = self.calcular_urgencia_temporal(tarefa.dias_restantes())
        prioridade = self._normalizar_prioridade(tarefa.prioridade_manual)
        densidade = self.calcular_densidade(tarefa.nome)

        return (self.peso_tempo * urgencia
                + self.peso_prioridade * prioridade
                + self.peso_densidade * densidade)


class RepositorioTarefas:
    def __init__(self, caminho_db="2° ano/8.outubro/tarefas_gestor_ia.db"):
        self.caminho_db = caminho_db
        self.criar_tabela()

    def _conectar(self):
        conexao = sqlite3.connect(self.caminho_db)
        return conexao, conexao.cursor()

    def criar_tabela(self):
        conexao, cursor = self._conectar()
        try:
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS tarefas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    categoria TEXT NOT NULL,
                    prioridade_manual INTEGER NOT NULL,
                    data_entrega TEXT NOT NULL,
                    score_ia REAL NOT NULL DEFAULT 0
                )
                """
            )
            conexao.commit()
        finally:
            conexao.close()

    def inserir(self, tarefa):
        conexao, cursor = self._conectar()
        try:
            cursor.execute(
                "INSERT INTO tarefas "
                "(nome, categoria, prioridade_manual, data_entrega, score_ia) "
                "VALUES (?, ?, ?, ?, ?)",
                (tarefa.nome, tarefa.categoria, tarefa.prioridade_manual,
                 tarefa.data_entrega.isoformat(), tarefa.score_ia),
            )
            conexao.commit()
            tarefa.id = cursor.lastrowid
            return tarefa.id
        finally:
            conexao.close()

    def listar_todas(self):
        conexao, cursor = self._conectar()
        try:
            cursor.execute(
                "SELECT id, nome, categoria, prioridade_manual, "
                "data_entrega, score_ia FROM tarefas"
            )
            linhas = cursor.fetchall()
        finally:
            conexao.close()

        return [
            Tarefa(l[0], l[1], l[2], l[3],
                   date.fromisoformat(l[4]), l[5])
            for l in linhas
        ]

    def contar(self):
        conexao, cursor = self._conectar()
        try:
            cursor.execute("SELECT COUNT(*) FROM tarefas")
            return cursor.fetchone()[0]
        finally:
            conexao.close()


class AplicacaoGerenciador(ctk.CTk):
    CATEGORIAS = ["Desenvolvimento", "Estudo", "Trabalho", "Pessoal", "Outro"]
    PRIORIDADES = ["1", "2", "3", "4", "5"]

    def __init__(self, repositorio, priorizador):
        super().__init__()
        self.repositorio = repositorio
        self.priorizador = priorizador

        self.title("Gerenciador de Tarefas com Priorizacao")
        self.geometry("900x620")
        self.minsize(760, 520)

        self._montar_formulario()
        self._montar_listagem()
        self.atualizar_listagem()

    def _montar_formulario(self):
        quadro = ctk.CTkFrame(self)
        quadro.pack(fill="x", padx=15, pady=(15, 8))
        quadro.grid_columnconfigure((0, 1, 2, 3), weight=1)

        ctk.CTkLabel(quadro, text="Nome da tarefa").grid(
            row=0, column=0, columnspan=4, sticky="w", padx=10, pady=(10, 0))
        self.entrada_nome = ctk.CTkEntry(
            quadro, placeholder_text="Ex.: Corrigir bug de login")
        self.entrada_nome.grid(
            row=1, column=0, columnspan=4, sticky="ew", padx=10, pady=(0, 8))

        ctk.CTkLabel(quadro, text="Categoria").grid(
            row=2, column=0, sticky="w", padx=10)
        ctk.CTkLabel(quadro, text="Prioridade (1-5)").grid(
            row=2, column=1, sticky="w", padx=10)
        ctk.CTkLabel(quadro, text="Entrega (DD/MM/AAAA)").grid(
            row=2, column=2, sticky="w", padx=10)

        self.combo_categoria = ctk.CTkComboBox(
            quadro, values=self.CATEGORIAS, state="readonly")
        self.combo_categoria.set(self.CATEGORIAS[0])
        self.combo_categoria.grid(row=3, column=0, sticky="ew", padx=10, pady=(0, 10))

        self.combo_prioridade = ctk.CTkComboBox(
            quadro, values=self.PRIORIDADES, state="readonly")
        self.combo_prioridade.set("3")
        self.combo_prioridade.grid(row=3, column=1, sticky="ew", padx=10, pady=(0, 10))

        self.entrada_data = ctk.CTkEntry(quadro, placeholder_text="25/12/2026")
        self.entrada_data.grid(row=3, column=2, sticky="ew", padx=10, pady=(0, 10))

        self.botao_adicionar = ctk.CTkButton(
            quadro, text="Adicionar", command=self.adicionar_tarefa)
        self.botao_adicionar.grid(row=3, column=3, sticky="ew", padx=10, pady=(0, 10))

        self.rotulo_status = ctk.CTkLabel(self, text="", anchor="w")
        self.rotulo_status.pack(fill="x", padx=20)

    def _montar_listagem(self):
        barra = ctk.CTkFrame(self, fg_color="transparent")
        barra.pack(fill="x", padx=15, pady=(8, 0))

        self.rotulo_total = ctk.CTkLabel(barra, text="")
        self.rotulo_total.pack(side="left", padx=5)

        ctk.CTkButton(barra, text="Atualizar", width=100,
                      command=self.atualizar_listagem).pack(side="right", padx=5)

        self.caixa_texto = ctk.CTkTextbox(
            self, font=("Courier New", 13), wrap="none")
        self.caixa_texto.pack(fill="both", expand=True, padx=15, pady=(8, 15))
        self.caixa_texto.configure(state="disabled")

    def _mostrar_status(self, mensagem, erro=False):
        cor = "#e5484d" if erro else "#30a46c"
        self.rotulo_status.configure(text=mensagem, text_color=cor)

    def adicionar_tarefa(self):
        nome = self.entrada_nome.get().strip()
        categoria = self.combo_categoria.get()
        prioridade = int(self.combo_prioridade.get())
        texto_data = self.entrada_data.get().strip()

        if not nome:
            self._mostrar_status("Informe o nome da tarefa.", erro=True)
            return

        try:
            data_entrega = datetime.strptime(texto_data, "%d/%m/%Y").date()
        except ValueError:
            self._mostrar_status("Data invalida. Use DD/MM/AAAA.", erro=True)
            return

        tarefa = Tarefa(None, nome, categoria, prioridade, data_entrega)
        tarefa.score_ia = self.priorizador.calcular_score(tarefa)
        self.repositorio.inserir(tarefa)

        self.entrada_nome.delete(0, "end")
        self.entrada_data.delete(0, "end")
        self._mostrar_status("Tarefa adicionada.")
        self.atualizar_listagem()

    @staticmethod
    def _ajustar(texto, largura):
        texto = str(texto)
        if len(texto) > largura:
            texto = texto[:largura - 1] + "…"
        return texto.ljust(largura)

    def atualizar_listagem(self):
        tarefas = self.repositorio.listar_todas()

        # O score depende da data de hoje, entao e recalculado a cada exibicao.
        for tarefa in tarefas:
            tarefa.score_ia = self.priorizador.calcular_score(tarefa)
        tarefas.sort(key=lambda t: t.score_ia, reverse=True)

        colunas = [("ID", 4), ("Tarefa", 32), ("Categoria", 16),
                   ("Prio", 5), ("Entrega", 11), ("Dias", 6), ("Score", 6)]
        cabecalho = " ".join(self._ajustar(n, w) for n, w in colunas)
        linhas = [cabecalho, "-" * len(cabecalho)]

        for t in tarefas:
            valores = [t.id, t.nome, t.categoria, t.prioridade_manual,
                       t.data_entrega.strftime("%d/%m/%Y"),
                       t.dias_restantes(), f"{t.score_ia:.2f}"]
            linhas.append(" ".join(
                self._ajustar(v, w) for v, (_, w) in zip(valores, colunas)))

        self.caixa_texto.configure(state="normal")
        self.caixa_texto.delete("1.0", "end")
        self.caixa_texto.insert("1.0", "\n".join(linhas))
        self.caixa_texto.configure(state="disabled")

        self.rotulo_total.configure(
            text=f"Total de tarefas: {self.repositorio.contar()}")


if __name__ == "__main__":
    ctk.set_appearance_mode("system")
    app = AplicacaoGerenciador(RepositorioTarefas(), PriorizadorIA())
    app.mainloop()
    

        