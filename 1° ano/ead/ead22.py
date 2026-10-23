import matplotlib.pyplot as plt
jog=[]
pnt=[]
media=0
idpnt=0
cont=[]
for i in range(5):
    idade=int(input("Digite sua idade: "))
    jog.append(idade)
    num=int(input("Pontos: "))
    pnt.append(num)
    if num==0:
        media+=idade
    if num>idpnt:
        idpnt=idade
    cont.append(i+1)
print("Idade do jogador com mais pontos: ",idpnt)
if media>0:
    print("Média dos jogadores com 0 pontos: ",media/5)
else:
    print("Todos os jogadores pontuaram")
plt.plot(cont,jog, 'g+--')
plt.title("Idade dos jogadores")
plt.grid(True)
plt.xlabel("Idade")
plt.show()

widht=0.5
plt.bar(cont, pnt,widht, color="red")
plt.xlabel('Pontos')
plt.title('Pontos de cada jogador')
plt.show()

