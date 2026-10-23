vet=[]
for i in range(32):
    vet.append=1
while i>32:
    opcao=int(input("Digite sua opção:"))
    if opcao==0:
        n=int(input("Posição no ônibus: "))
        vet.append(n)
    elif opcao==1:
        n=int(input("Lugar para liberar no ônibus: "))
        if n!=vet.append:
            print("Esse lugar já está vazio")
        else:
            vet.remove(n)
    elif opcao==2:
        print(vet)