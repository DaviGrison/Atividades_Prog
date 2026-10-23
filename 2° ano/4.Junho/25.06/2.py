soma_notas = 0
qtd_alunos = 0
try:
    with open("notas.txt", "r", encoding="utf-8") as arq:
        lista = arq.readlines()
        for linha in lista:
            try:
                partes = linha.split(",")
                nota = float(partes[1].strip())
                soma_notas += nota
                qtd_alunos += 1
            except ValueError:
                print(f"Linha inválida: '{linha.strip()}'")
        if qtd_alunos > 0:
            print(f'Média das notas: {soma_notas/qtd_alunos:.2f}')
        else:
            print("Nehuma nota válida foi processada.")
except FileNotFoundError:
    print("O arquivo não foi encontrado.")