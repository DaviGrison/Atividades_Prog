def menu():
    print("1- Exibir teatro " \
    "2- Reserva lugar " \
    "3- Libera lugar " \
    "4- Totl livres e ocupados" \
    "5- Fileira mais ocupada" \
    "6- Fileira menos ocupada" \
    "7- Lugares livres ao lado" \
    "8- Grava teatro" \
    "9- Lê teatro" \
    "0- Sair")
def preenchematriz():
    for l in range (10):
        v=[]
        for c in range(12):
            v.append(0)
        teatro.append(v)
    return teatro

def lugar(teatro):
    fileira=int(input("Digite a fileira:"))
    cad=int(input("Qual a cadeira?"))
    teatro[fileira][cad]=1
    return teatro

def liberar(teatro):
    fileira=int(input("Digite a fileira:"))
    cad=int(input("Qual a cadeira?"))
    teatro[fileira][cad]=0
    return teatro

def ocupado_livre(teatro):
    cont1=0
    cont0=0
    for l in range(10):
        for c in range(12):
            if teatro[l][c]==1:
                cont1=cont1+1
            if teatro[l][c]==0:
                cont0=cont0+1
    print("Ocupados: ",cont1," Livres: ",cont0)
    return teatro

def exibe():
    for l in range(10):
        print(teatro[l])

teatro=[]
teatro=preenchematriz()
for i in range (10):
    menu()
    op=int(input("Digite sua opção: "))
    if op==1:
        exibe()
    if op==0:
        break
    if op==2:
        exibe()
        teatro=lugar(teatro)
    if op==3:
        exibe()
        teatro=liberar(teatro)
    if op==4:
        teatro=ocupado_livre(teatro)