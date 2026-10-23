altura=[]
peso=[]
idade=[]
cont=0
for i in range (10):
    i=int(input("Digite sua idade: "))
    idade.append(i)
    p=float(input("Peso: "))
    peso.append(p)
    h=float(input("Altura: "))
    altura.append(h)
    cont=cont+h
media=cont/10
dados=[]
for i in range (10):
   dados.append([idade[i], peso[i], altura[i]])
dados.sort(key=lambda x: x[0], reverse=True)
print("Média de altura: ",media)
for i in range(10):
    id= dados[i][0]
    ps= dados[i][1]
    at= dados[i][2]
    if at<media:
        print("Idade ",id," Peso: ",ps," Altura: ",at)

