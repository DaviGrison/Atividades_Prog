import customtkinter as ctk

ctk.set_appearance_mode('dark')

app = ctk.CTk()
app.title('Tarefas')
app.geometry('300x300')

op1 = ctk.CTkEntry(app, placeholder_text='Digite uma tarefa')
op1.pack(pady=10)
resultado_label = ctk.CTkLabel(app, text='')
resultado_label.pack(pady=10)

def adicionar_tarefa():
    tarefa = op1.get().strip()
    op1.delete(0, 'end')
    resultado_label.configure(
        text='Tarefa adicionada.' if tarefa else 'Digite uma tarefa primeiro.'
    )


botao_somar = ctk.CTkButton(app, text='Adicionar tarefa', command=adicionar_tarefa)
botao_somar.pack(pady=20)

app.mainloop()