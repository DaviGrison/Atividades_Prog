#1) Faça um programa em Python que leia uma matriz valor de 4 linhas e 4 colunas, possivelmente com elementos repetidos. A seguir, o programa deve ler, 5 valores e, para cada um:
#- verifique se o valor ocorre ou não na matriz, escrevendo a posição (linha e coluna) em que foi encontrada a primeira ocorrência do mesmo;
#- se ele não está na matriz, escrever a mensagem "não tem".
m=[]
vet=[]
vet2=[]
for l in range(4):
    for c in range(4):
        n=int(input("Número: "))
        vet.append(n)
    m.append(vet)
    vet=[]
for i in range(5):
    n2=int(input("Conferir: "))
    vet2.append(n2)
for l in range(4):
    for c in range(4):
        for i in range(5):
            if vet==m:
                print("Número ",m," Linha: ",l," Coluna: ",c,"\n")
            else:
                print("Não tem \n")
