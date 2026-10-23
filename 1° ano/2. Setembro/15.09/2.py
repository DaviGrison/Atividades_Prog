g = []
print("Gabarito: ")
for i in range(1, 4):
    r = input("questão " + str(i) + " : ")
    while r not in ('a', 'b', 'c', 'd', 'e'):
        print("opção inválida")
        r = input("questão " + str(i) + ": ")
    g.append(r)
for a in range(5):
    ra = []
    cont = 0
    print("respostas do aluno " + str(a + 1))
    for i in range(1, 4):
        r = input("questão " + str(i) + " : ")
        while r not in ('a', 'b', 'c', 'd', 'e'):
            print("opção inválida")
            r = input("questão " + str(i) + ": ")
        ra.append(r)
    for i in range(3):
        if ra[i] == g[i]:
            cont = cont + 1
    print("O aluno " + str(a + 1) + " teve " + str(cont) + " acertos")
    