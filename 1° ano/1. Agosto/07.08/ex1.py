quant=int(input("Quant: "))
n=101
while quant>0:
    cont=0
    for d in range (1,n+1):
        if n%d==0:
            cont=cont+1
    if cont==2:
        print (n)
        quant=quant-1
    n=n+2