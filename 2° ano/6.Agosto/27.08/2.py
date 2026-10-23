import tkinter as tk
import customtkinter as ctk  
class MeuApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Tarefas")
        self.geometry("300x300")
        self.construir_tela()
    def construir_tela(self):
        self.label_titulo = tk.Label(self, text="Tarefas: ")
        self.label_titulo.pack(pady=20)
        self.tarefa = ctk.CTkEntry(self, placeholder_text='Digitar a tarefa: ')
        self.tarefa.pack(pady=20)
        self.botao = tk.Button(self, text="Adicionar", command=self.acao_botao)
        self.botao.pack()

    def acao_botao(self):
        self.label_titulo.configure(text="Tarefa adicionada!")

app = MeuApp()
app.mainloop()