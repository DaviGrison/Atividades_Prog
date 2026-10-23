# Importa a biblioteca customtkinter para a interface gráfica
import customtkinter as ctk

# Configurações iniciais de aparência da interface
ctk.set_appearance_mode("System")  # Segue o tema do sistema operacional (claro/escuro)
ctk.set_default_color_theme("blue") # Define a cor padrão dos componentes

# Construção da Janela Principal
janela = ctk.CTk()
janela.title("Organizador de Tarefas")
janela.geometry("600x550")

# Título da Aplicação
ctk.CTkLabel(janela, text="Gerenciador de Tarefas", font=("Arial", 20, "bold")).pack(pady=10)

# Frame para agrupar e organizar o formulário de entrada de dados
frame_form = ctk.CTkFrame(janela)
frame_form.pack(pady=10, padx=20, fill="x")

# Campo: Nome da tarefa
ctk.CTkLabel(frame_form, text="Nome da tarefa:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_nome = ctk.CTkEntry(frame_form, width=300)
entry_nome.grid(row=0, column=1, padx=10, pady=10)

# Campo: Categoria
ctk.CTkLabel(frame_form, text="Categoria:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry_categoria = ctk.CTkEntry(frame_form, width=300)
entry_categoria.grid(row=1, column=1, padx=10, pady=10)

# Campo: Data
ctk.CTkLabel(frame_form, text="Data (dd/mm/aaaa):").grid(row=2, column=0, padx=10, pady=10, sticky="w")
entry_data = ctk.CTkEntry(frame_form, width=300)
entry_data.grid(row=2, column=1, padx=10, pady=10)

# Campo: Prioridade (Utilizando ComboBox)
ctk.CTkLabel(frame_form, text="Prioridade:").grid(row=3, column=0, padx=10, pady=10, sticky="w")
opcoes_prioridade = ["1 - Urgente", "2 - Normal", "3 - Baixa"]
combo_prioridade = ctk.CTkComboBox(frame_form, values=opcoes_prioridade, width=300)
combo_prioridade.grid(row=3, column=1, padx=10, pady=10)
combo_prioridade.set("2 - Normal") # Define um valor padrão inicial

# Frame para agrupar os botões de ação na interface
frame_botoes = ctk.CTkFrame(janela, fg_color="transparent")
frame_botoes.pack(pady=10)

# Botão para adicionar a tarefa
btn_incluir = ctk.CTkButton(frame_botoes, text="Incluir Tarefa", fg_color="green", hover_color="darkgreen")
btn_incluir.pack(side="left", padx=15)

# Botão para listar as tarefas
btn_listar = ctk.CTkButton(frame_botoes, text="Listar Tarefas Existentes")
btn_listar.pack(side="left", padx=15)

# Área de Texto que servirá como listbox para exibição das tarefas
caixa_texto = ctk.CTkTextbox(janela, width=560, height=180)
caixa_texto.pack(pady=15)

# Loop principal para manter a interface gráfica em execução
janela.mainloop()