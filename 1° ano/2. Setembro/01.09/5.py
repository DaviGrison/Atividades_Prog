vet=[]
somatot=0
for i in range(10):
    n=int(input("Digite um número: "))
    vet.append(n)
    somatot=somatot+n
for i in range(10):
    media=somatot/10
    if vet[i]>media:
        print(f"O número {vet[i]} é maior que a média {media}")