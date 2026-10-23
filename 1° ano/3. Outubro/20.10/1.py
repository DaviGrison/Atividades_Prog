tam=30
diasmes=[0]
dia=int(input("Qual dia do mes? "))
while dia<1 or dia>30:
    print("Dia inválido")
    dia=int(input("Qual dia do mes? "))
print("1-Domingo " \
"2-Segunda " \
"3-Terça " \
"4-Quarta " \
"5-Quinta " \
"6-Sexta " \
"7-Sábado")
ds=int(input("Dia da semana (entre 0 e 6)"))
while ds<1 or ds>7:
    print("dia inválido ")
    ds=int(input("Dia da semana (entre 0 e 6)"))
pos=dia-1
diasmes[pos]=ds
d=ds
while pos>=0:
    if d>1:
        d=d-1
    else:
        d=7
    diasmes[pos]=d
    pos=pos-1
print(diasmes)