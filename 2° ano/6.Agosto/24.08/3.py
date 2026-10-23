import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog
from tkinter.font import Font
import customtkinter as ctk
import time

# =====================================================================
# CONFIGURAÇÕES GERAIS DO CUSTOMTKINTER
# =====================================================================
ctk.set_appearance_mode("Dark")  # Define o modo padrão de aparência ("Dark", "Light" ou "System")
ctk.set_default_color_theme("blue")  # Define a paleta de cores padrão ("blue", "green", "dark-blue")


# =====================================================================
# EXEMPLOS PARTE 1: DIÁLOGOS CLÁSSICOS DO TKINTER (Comentados ou chamados separadamente)
# =====================================================================

def demonstrar_messagebox():
    """Exemplos de caixas de mensagens simples (Alerta, Erro e Informação)."""
    # Exibe uma caixa de mensagem informativa padrão
    messagebox.showinfo(
        title="Sucesso",
        message="Sua automação rodou corretamente!"
    )

    # Exibe uma caixa de aviso amarela
    messagebox.showwarning(
        title="Aviso",
        message="Atenção: Espaço em disco baixo."
    )

    # Exibe uma caixa de erro vermelha
    messagebox.showerror(
        title="Erro",
        message="Não foi possível conectar ao banco de dados."
    )


def demonstrar_simpledialog():
    """Exemplo de caixa simples para pedir entrada do usuário (Texto, Inteiro ou Decimal)."""
    # Pede uma string do usuário. Retorna None se cancelar
    nome_usuario = simpledialog.askstring(
        title="Identificação",
        prompt="Escreva o seu nome:"
    )

    if nome_usuario:
        print(f"Bem-vindo, {nome_usuario}!")
    else:
        print("Usuário cancelou a operação ou deixou em branco.")


def demonstrar_filedialog():
    """Exemplos de caixas de diálogo para selecionar arquivos ou pastas do sistema."""
    # 1. Selecionar um arquivo único com filtros específicos
    caminho_arquivo = filedialog.askopenfilename(
        title="Selecione a base de alunos atualizada",
        filetypes=[
            ("Arquivos de texto", "*.txt"),
            ("Planilhas Excel", "*.xlsx"),
            ("Todos os arquivos", "*.*")
        ]
    )
    if caminho_arquivo:
        print(f"Arquivo selecionado: {caminho_arquivo}")

    # 2. Selecionar múltiplos arquivos
    arquivos_selecionados = filedialog.askopenfilenames(
        title="Selecione os arquivos de logs"
    )
    if arquivos_selecionados:
        print(f"Lista de arquivos selecionados: {arquivos_selecionados}")

    # 3. Selecionar um diretório (pasta)
    pasta_selecionada = filedialog.askdirectory(
        title="Selecione a pasta de destino"
    )
    if pasta_selecionada:
        print(f"Pasta selecionada: {pasta_selecionada}")


# =====================================================================
# EXEMPLOS PARTE 2: APLICAÇÃO GRÁFICA MODERNA COM CUSTOMTKINTER (OOP)
# =====================================================================

class Aplicativo(ctk.CTk):
    """
    Classe principal do sistema que herda de ctk.CTk.
    Estrutura um painel completo com barra lateral e múltiplas abas utilizando CustomTkinter.
    """

    def __init__(self):
        super().__init__()

        # 1. Configurações da Janela Principal
        self.title("Sistema de Cadastro de Clientes")
        self.geometry("900x600")

        # 2. Configuração do Grid Layout (1 Linha x 2 Colunas)
        # Coluna 0 (Barra Lateral): Tamanho estático
        # Coluna 1 (Área de Conteúdo): Se expande conforme a tela aumenta
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # 3. Divisões Principais da Tela (Frames)
        # Barra Lateral (Estática à esquerda)
        self.barra_lateral = ctk.CTkFrame(self, width=200)
        self.barra_lateral.grid(row=0, column=0, sticky="nsew")

        # Janela de Abas (Se expande à direita)
        self.janela_abas = ctk.CTkTabview(self, width=400)
        self.janela_abas.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # Adição das abas ao Tabview
        self.janela_abas.add("Perfil")
        self.janela_abas.add("Preferências")
        self.janela_abas.add("Dashboard")
        self.janela_abas.add("Diálogos")  # NOVO: liga os diálogos clássicos a botões reais
        self.janela_abas.add("Fontes")  # NOVO: tkinter.font.Font vs ctk.CTkFont
        self.janela_abas.add("Layout")  # NOVO: padx/pady/ipadx/ipady + grid explicado

        # 4. Construir o Conteúdo de Cada Parte
        self.construir_aba_lateral()
        self.construir_aba_perfil()
        self.construir_aba_preferencias()
        self.construir_aba_sistema()
        self.construir_aba_dialogos()
        self.construir_aba_fontes()
        self.construir_aba_layout()

    # -----------------------------------------------------------------
    # CONSTRUÇÃO DOS COMPONENTES (WIDGETS)
    # -----------------------------------------------------------------

    def construir_aba_lateral(self):
        """Monta os componentes de controle na barra lateral esquerda."""
        # Título Principal do App
        self.titulo = ctk.CTkLabel(
            self.barra_lateral,
            text="Meu App",
            font=ctk.CTkFont(family="Arial", size=24, weight="bold")
        )
        self.titulo.pack(pady=(30, 5), padx=20)

        # Subtítulo (Utilizado para exibir dinamicamente o nível do usuário salvo)
        self.subtitulo = ctk.CTkLabel(
            self.barra_lateral,
            text="",
            font=ctk.CTkFont(family="Arial", size=12)
        )
        self.subtitulo.pack(pady=(0, 20))

        # Botão de Navegação rápida para o Dashboard
        self.botao_principal = ctk.CTkButton(
            self.barra_lateral,
            text="Dashboard Principal",
            command=self.ir_para_dashboard
        )
        self.botao_principal.pack(pady=30, padx=15)

        # Switch para ligar/desligar Modo Escuro (Fica no rodapé)
        self.switch_modo_dark = ctk.CTkSwitch(
            self.barra_lateral,
            text="Modo Escuro",
            command=self.mudar_modo_dark
        )
        self.switch_modo_dark.select()  # Ativa o switch por padrão pois iniciamos em "Dark"
        self.switch_modo_dark.pack(side="bottom", pady=20, padx=15)

    def construir_aba_perfil(self):
        """Monta o formulário de cadastro na primeira aba (Perfil)."""
        aba = self.janela_abas.tab("Perfil")

        # Campo de Entrada: Nome do Usuário
        self.campo_nome = ctk.CTkEntry(
            aba,
            placeholder_text="Digite seu nome completo",
            width=300
        )
        self.campo_nome.pack(pady=20)

        # Rótulo indicador para o nível de acesso
        self.radio_label = ctk.CTkLabel(
            aba,
            text="Nível de Usuário",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.radio_label.pack(pady=10)

        # Variável para rastrear a seleção dos RadioButtons
        self.nivel_usuario = ctk.IntVar(value=1)  # 1 = Básico, 2 = Admin

        # RadioButtons de Nível
        self.radio_basico = ctk.CTkRadioButton(
            aba,
            text="Básico",
            variable=self.nivel_usuario,
            value=1
        )
        self.radio_basico.pack(pady=5)

        self.radio_admin = ctk.CTkRadioButton(
            aba,
            text="Administrador",
            variable=self.nivel_usuario,
            value=2
        )
        self.radio_admin.pack(pady=5)

        # CheckBox: Notificações por e-mail
        self.checkbox_notificacoes = ctk.CTkCheckBox(
            aba,
            text="Receber notificações por e-mail"
        )
        self.checkbox_notificacoes.pack(pady=20)

        # Botão de Ação: Salvar Perfil (Customizado com cores verdes)
        self.botao_salvar_perfil = ctk.CTkButton(
            aba,
            text="Salvar Perfil",
            command=self.salvar_perfil,
            fg_color="green",
            hover_color="darkgreen"
        )
        self.botao_salvar_perfil.pack(pady=20)

    def construir_aba_preferencias(self):
        """Monta as preferências do sistema (Dropdown de idiomas e Slider de volume)."""
        aba = self.janela_abas.tab("Preferências")

        # Rótulo de Idioma
        self.label_idiomas = ctk.CTkLabel(
            aba,
            text="Selecione o idioma",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.label_idiomas.pack(pady=(20, 5))

        # Dropdown (OptionMenu): Idioma
        self.menu_idiomas = ctk.CTkOptionMenu(
            aba,
            values=["Português", "Inglês", "Espanhol"]
        )
        self.menu_idiomas.pack(pady=10)

        # Rótulo de Volume
        self.label_volume = ctk.CTkLabel(
            aba,
            text="Volume do Sistema",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.label_volume.pack(pady=(30, 5))

        # Slider de Volume (Gera eventos contínuos ao arrastar)
        self.slider_volume = ctk.CTkSlider(
            aba,
            from_=0,
            to=100,
            command=self.atualizar_volume
        )
        self.slider_volume.set(50)  # Inicia em 50%
        self.slider_volume.pack(pady=10)

        # Rótulo dinâmico que exibe o percentual selecionado pelo Slider
        self.label_valor_volume = ctk.CTkLabel(
            aba,
            text="50%",
            font=ctk.CTkFont(size=12)
        )
        self.label_valor_volume.pack(pady=5)

    def construir_aba_sistema(self):
        """Monta a aba de Dashboard com teste de carregamento por barra de progresso."""
        aba = self.janela_abas.tab("Dashboard")

        # Título da Seção
        self.label_carregamento = ctk.CTkLabel(
            aba,
            text="Testar carregamento do sistema",
            font=ctk.CTkFont(family="Arial", size=16, weight="bold")
        )
        self.label_carregamento.pack(pady=30)

        # ProgressBar: Barra de Progresso do Sistema
        self.barra_progresso = ctk.CTkProgressBar(aba, width=400)
        self.barra_progresso.set(0)  # Inicia vazia
        self.barra_progresso.pack(pady=10)

        # Botão para simular e iniciar o carregamento
        self.botao_progresso = ctk.CTkButton(
            aba,
            text="Iniciar Carregamento",
            command=self.carregar
        )
        self.botao_progresso.pack(pady=20)

    def construir_aba_dialogos(self):
        """
        Antes, demonstrar_messagebox / demonstrar_simpledialog / demonstrar_filedialog
        só existiam como funções soltas, chamadas manualmente no __main__.
        Aqui elas são ligadas a botões reais dentro do próprio app, exatamente
        no padrão command=self.metodo (sem parênteses) usado no resto do sistema.
        """
        aba = self.janela_abas.tab("Diálogos")

        ctk.CTkLabel(
            aba,
            text="Caixas de diálogo prontas do Tkinter",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=(20, 5))

        # Label vazio: será preenchido via .configure() conforme o padrão do sistema
        self.label_resultado_dialogo = ctk.CTkLabel(aba, text="Resultado aparece aqui")
        self.label_resultado_dialogo.pack(pady=(0, 20))

        ctk.CTkButton(
            aba, text="messagebox (info / aviso / erro)",
            command=demonstrar_messagebox
        ).pack(pady=5)

        ctk.CTkButton(
            aba, text="simpledialog.askstring(...)",
            command=self.rodar_simpledialog
        ).pack(pady=5)

        ctk.CTkButton(
            aba, text="filedialog.askopenfilename(...)",
            command=self.rodar_filedialog
        ).pack(pady=5)

        ctk.CTkLabel(
            aba,
            text="Sempre validamos o retorno (None = usuário cancelou)\nantes de usar o valor na lógica do sistema.",
            font=ctk.CTkFont(size=11),
            text_color="gray60",
            justify="left"
        ).pack(pady=(15, 0))

    def construir_aba_fontes(self):
        """
        O artigo mostra DUAS formas de definir fonte no Tkinter puro:
        tupla direta ("Arial", 22, "bold") ou objeto Font (mais legível e
        reutilizável). O CustomTkinter tem seu próprio ctk.CTkFont, já usado
        no resto deste sistema — aqui comparamos os dois lado a lado.
        """
        aba = self.janela_abas.tab("Fontes")

        ctk.CTkLabel(
            aba, text="ctk.CTkFont (usado no restante do sistema)",
            font=ctk.CTkFont(family="Arial", size=16, weight="bold")
        ).pack(pady=(20, 5))

        # IMPORTANTE: um objeto tkinter.font.Font NÃO é aceito por widgets ctk
        # (CTkLabel, CTkButton etc). O CustomTkinter só aceita tupla ou CTkFont
        # — é o próprio framework quem valida isso e lança ValueError se você
        # tentar passar um Font "puro" para um CTkLabel.
        # Por isso, a fonte tkinter.font.Font só pode viver em um widget tk
        # CLÁSSICO (tk.Label), mesmo dentro de uma janela ctk.CTk.
        self.fonte_tk_pura = Font(family="Arial", size=16, weight="bold", slant="roman")
        # bg fixo em tom escuro: como widgets tk clássicos não seguem o tema
        # do CustomTkinter automaticamente, e este app roda travado em modo
        # Dark (ctk.set_appearance_mode("Dark")), definimos a cor manualmente
        # para o Label não aparecer com fundo cinza claro destoando do resto.
        self.label_fonte_pura = tk.Label(
            aba,
            text="tkinter.font.Font só funciona em tk.Label (widget clássico)",
            font=self.fonte_tk_pura,
            bg="#2b2b2b",
            fg="white",
        )
        self.label_fonte_pura.pack(pady=5)

        ctk.CTkButton(
            aba, text="Alternar itálico (mostra .configure() na fonte)",
            command=self.alternar_italico
        ).pack(pady=15)

        ctk.CTkLabel(
            aba,
            text=(
                "Diferença prática:\n"
                "- ctk.CTkFont acompanha o tema/escala do CustomTkinter.\n"
                "- tkinter.font.Font é útil para reaproveitar fontes\n"
                "  entre widgets tk clássicos e ctk no mesmo projeto."
            ),
            font=ctk.CTkFont(size=11), text_color="gray60", justify="left"
        ).pack(pady=(20, 0))

    def construir_aba_layout(self):
        """
        Reúne dois conceitos de posicionamento que o artigo trata separado:
        1) padx/pady (margem externa) x ipadx/ipady (preenchimento interno);
        2) Grid System com weight e sticky, isolado do resto da tela para
           o aluno ver claramente o que cada parâmetro faz.
        """
        aba = self.janela_abas.tab("Layout")

        ctk.CTkLabel(
            aba, text="padx / pady x ipadx / ipady",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(pady=(15, 5))

        ctk.CTkButton(aba, text="Sem padding").pack()
        ctk.CTkButton(aba, text="pady=15 (margem externa)").pack(pady=15)
        ctk.CTkButton(aba, text="ipadx=25, ipady=10 (preenchimento interno)").pack(ipadx=25, ipady=10, pady=5)

        ctk.CTkLabel(
            aba, text="Grid System: coluna fixa x coluna expansível",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(pady=(25, 5))

        # Mini-demo isolada de grid, para não misturar com o layout principal da janela
        painel_grid = ctk.CTkFrame(aba)
        painel_grid.pack(fill="both", expand=True, padx=10, pady=(0, 15))
        painel_grid.grid_columnconfigure(1, weight=1)  # coluna 1 expande
        painel_grid.grid_rowconfigure(0, weight=1)

        coluna_fixa = ctk.CTkFrame(painel_grid, width=140, fg_color="#1f6aa5")
        coluna_fixa.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=8)
        ctk.CTkLabel(coluna_fixa, text="weight=0\n(fixa)").pack(expand=True)

        coluna_expande = ctk.CTkFrame(painel_grid)
        coluna_expande.grid(row=0, column=1, sticky="nsew", pady=8)
        ctk.CTkLabel(coluna_expande, text="weight=1, sticky='nsew'\n(expande com a janela)").pack(expand=True)

    # -----------------------------------------------------------------
    # LÓGICAS E FUNCIONALIDADES DO SISTEMA (MÉTODOS DOS BOTÕES)
    # -----------------------------------------------------------------

    def rodar_simpledialog(self):
        """Chama o simpledialog clássico e mostra o resultado na própria tela via .configure()."""
        nome = simpledialog.askstring(title="Identificação", prompt="Escreva o seu nome:")
        resultado = nome if nome else "(cancelado ou vazio)"
        self.label_resultado_dialogo.configure(text=f"simpledialog retornou: {resultado}")

    def rodar_filedialog(self):
        """Chama o filedialog clássico e mostra o caminho selecionado na própria tela."""
        caminho = filedialog.askopenfilename(
            title="Selecione um arquivo",
            filetypes=[("Todos os arquivos", "*.*")]
        )
        resultado = caminho if caminho else "(cancelado)"
        self.label_resultado_dialogo.configure(text=f"filedialog retornou: {resultado}")

    def alternar_italico(self):
        """Alterna o slant da fonte tkinter.font.Font em tempo real, sem recriar o widget."""
        atual = self.fonte_tk_pura.actual()
        novo_slant = "roman" if atual["slant"] == "italic" else "italic"
        self.fonte_tk_pura.configure(slant=novo_slant)

    def ir_para_dashboard(self):
        """Altera a aba ativa do tabview programaticamente para a aba 'Dashboard'."""
        self.janela_abas.set("Dashboard")

    def mudar_modo_dark(self):
        """Verifica o estado do Switch e altera dinamicamente o tema do aplicativo."""
        if self.switch_modo_dark.get() == 1:
            ctk.set_appearance_mode("Dark")
        else:
            ctk.set_appearance_mode("System")  # Adota o tema padrão claro/cinza do SO do usuário

    def salvar_perfil(self):
        """Resgata os dados preenchidos no formulário e atualiza a barra lateral."""
        nome = self.campo_nome.get()

        # Determina o nível de usuário com base na variável conectada
        if self.nivel_usuario.get() == 2:
            nivel = "Administrador"
        else:
            nivel = "Básico"

        receber_notif = "Sim" if self.checkbox_notificacoes.get() == 1 else "Não"

        # Printa no terminal para acompanhamento do desenvolvedor
        print(f"Nome: {nome} | Nível: {nivel} | Receber Notificações: {receber_notif}")

        # Macete Visual: Atualiza o título e subtítulo vazios da barra lateral
        if nome.strip():
            self.titulo.configure(text=nome)
        self.subtitulo.configure(text=nivel)

    def atualizar_volume(self, novo_valor):
        """
        Atualiza o texto abaixo do slider com o valor inteiro arredondado.
        Parâmetro 'novo_valor' é passado automaticamente pelo ctk.CTkSlider.
        """
        self.label_valor_volume.configure(text=f"{int(novo_valor)}%")

    def carregar(self):
        """Simula o progresso de carregamento de dados em tempo real na interface."""
        # Desabilita o botão para evitar cliques duplicados durante a execução
        self.botao_progresso.configure(state="disabled", text="Carregando...")

        for i in range(100):
            # A propriedade .set() da barra de progresso espera um float de 0.0 a 1.0
            percentual = (i + 1) / 100
            self.barra_progresso.set(percentual)

            # Força a interface visual a se atualizar dinamicamente de imediato
            self.update()

            # Simula a latência de carregamento da rede ou processamento de arquivos
            time.sleep(0.02)

            # Restaura o botão após o carregamento completo
        self.botao_progresso.configure(state="normal", text="Iniciar Carregamento")


# =====================================================================
# PONTO DE ENTRADA DO SCRIPT
# =====================================================================
if __name__ == "__main__":
    # Os diálogos clássicos (messagebox, simpledialog, filedialog) não precisam
    # mais ser descomentados aqui: estão ligados a botões reais na aba "Diálogos".
    # demonstrar_filedialog() continua disponível como função solta, caso queira
    # rodar a demonstração completa (arquivo + múltiplos arquivos + pasta) via terminal.

    # INICIALIZAÇÃO DO APP CUSTOMTKINTER COMPLETO
    app = Aplicativo()
    app.mainloop()