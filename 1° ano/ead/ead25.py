def nota():
    cont=0
    for i in range(3):
        nota=float(input("Nota: "))
        cont+=nota
    media=cont/3
    if media>6:
        print("Aprovado")
    elif media<6 and media>=4:
        print("Verificação Suplementar")
    else:
        print("Reprovado")

nota()
        
