import customtkinter as ctk

ctk.set_appearance_mode('dark')

app = ctk.CTk()
app.title('Calculadora')
app.geometry('300x300')

op1 = ctk.CTkEntry(app, placeholder_text='Digite um número: ')
op2 = ctk.CTkEntry(app, placeholder_text='Digite um número: ')
op1.pack(pady=(30, 10))
op2.pack(pady=10)
resultado_label = ctk.CTkLabel(app, text='Resultado: ')
resultado_label.pack(pady=10)

def somar():
    n1 = float(op1.get())
    n2 = float(op2.get())
    soma = n1 + n2
    resultado_label.configure(text=f'Resultado: {soma}')


botao_somar = ctk.CTkButton(app, text='Somar', command=somar)
botao_somar.pack(pady=20)

app.mainloop()