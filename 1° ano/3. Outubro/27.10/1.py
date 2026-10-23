jog=int(input("Quantos jogadores: "))
mat=[]
total=[]
maior=0
for i in range(jog):
    v=[]
    n=input("nome: ")
    v.append(n)
    total.append(0)
    for j in range(1,8):
        pnt=int(input("pontos na fase"+str(j)+": "))
        v.append(pnt)
        total=[i]=total[i]+pnt
    mat.append(pnt)
    if total[i]>maior:
        maior=total[i]
for i in range(jog):
    print(mat[i])
for i in range(jog):
    zero=0
    for j in range(1,8):
        if mat[i][j]==0:
            zero=zero+1
            break
        if zero==0:
            