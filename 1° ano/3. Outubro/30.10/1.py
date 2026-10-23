#Faça um programa em Python que leia números inteiros positivos. O programa deve ter funções para:
#verificar e escrever se cada número é primo ou não
#escrever os divisores no número
#escrever o fatorial do numero
def primo(x):
    d=1
    cont=0
    while d<=x:
        if x%d==0:
            cont+=1
        d+=1
    if cont==2:
        return "primo"
    else:
        return "não primo"
def divisores (x):
    d=1
    cont=0
    while d<=x:
        if x%d==0:
            print(d)
        d+=1
def fatorial (x):
    fat=1
    for i in range(1,x+1):
        fat=fat*i
    return fat
def menu():
    print("Escolha uma das opções"
    "1 - Primo"
    "2 - Divisores"
    "3 - Fatorial ")
for i in range(5):
    x=int(input("Número: "))
    menu()
    op=int(input("Digite sua opção: "))
    if x>0:
        if op==1:
            print(primo(x))
        if op==2:
            print("Divisores de ",x)
            print(divisores(x))
        if op==3:
            print("Fatorial de ",x)
            print(fatorial(x))
