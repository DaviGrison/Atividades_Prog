velha = [[2,0,1],[0,0,1],[2,1,0]]
v = 0
for i in range(3):
    jog=velha[i][0]
    if jog!=0:
        if velha[i][0]==velha[i][1] and velha[i][1]==velha[i][2]:
            print("vencedor é o jogador: ",jog)
            v=1
            break
if v==0:
    for i in range(3):
        jog=velha[0][i]
        if velha[0][i]==velha[1][i] and velha[1][i]==velha[2][i]:
            print("vencedor é o jogador: ",jog)
            v=1
            break