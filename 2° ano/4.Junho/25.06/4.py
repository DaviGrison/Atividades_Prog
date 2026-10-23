nome = input("Digite seu nome: ")
cpf = input("CPF (apenas números): ").strip()

try:
    if not cpf.isdigit() or len(cpf) != 11:
        raise ValueError("O CPF deve conter exatamente 11 números.")
    with open("clientes.txt", "a", encoding="utf-8") as arq:
        arq.write(f"{nome}, {cpf}\n")
    print("Cliente cadastrado")
except ValueError as erro:
    print(f"Erro de validação: {erro}")