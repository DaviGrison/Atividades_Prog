vetalunos = []
vetnotas = []
soma_notas = 0
for i in range(10):
    aluno = input("Digite seu nome: ")
    vetalunos.append(aluno)
    while True:
        nota = float(input("Digite sua nota (0 a 100): "))
        if 0 <= nota <= 100:
            vetnotas.append(nota)
            soma_notas += nota
            break
        else:
            print("Nota inválida! Digite um valor entre 0 e 100.")
media = soma_notas / 10
print(f"Média das notas: {media:.2f}")
cont_acima = 0
print("\nEstudantes com notas iguais ou acima da média:")
for i in range(10):
    if vetnotas[i] >= media:
        cont_acima += 1
        print(f"Aluno: {vetalunos[i]}, Nota: {vetnotas[i]:.2f}")
print(f"Total de estudantes com nota igual ou acima da média: {cont_acima}")
cont_abaixo = 0
print("\nEstudantes com notas abaixo da média:")
for i in range(10):
    if vetnotas[i] < media:
        cont_abaixo += 1
        print(f"Aluno: {vetalunos[i]}, Nota: {vetnotas[i]:.2f}")
print(f"Total de estudantes com nota abaixo da média: {cont_abaixo}")
