vpeso=[]
valtura=[]
vnome=[]
mediaaltura=0
mediapeso=0
for i in range(10):
    nome=input("Nome: ")
    altura=float(input("Altura: "))
    peso=float(input("Peso: "))
    valtura.append(altura)
    vpeso.append(peso)
    vnome.append(nome)
    mediaaltura=mediaaltura+altura
    mediapeso=mediapeso+peso
mediaalturatot=mediaaltura/10
mediapesotot=mediapeso/10
for i in range(10):
    if valtura[i]>mediaalturatot:
        print("Nome:", vnome[i],"Altura: ",valtura[i],"Média: ",mediaalturatot)
for i in range(10):
    if vpeso[i]>mediapesotot:
        print("Nome:", vnome[i],"Peso: ",vpeso[i],"Média: ",mediapesotot)