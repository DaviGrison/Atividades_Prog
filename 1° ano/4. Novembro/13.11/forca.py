import random
palavras=['pera', 'banana', 'jaca', 'mamao', 'abacaxi']
def p():
    sorteado=random.randint(0,4)
    return sorteado

def linhas(t):
    t=[]
    for i in range(tam):
        t.append('_')    
    return t

def opcao(tam,texto,t):
    global erros
    cont=0
    while cont<tam and erros<6:   
        op=input("Digite uma letra: ")
        letras=0
        encontrou=False
        for i in range(len(texto)):
            if op==texto[i]:
                t[i]=op
                letras+=1
                encontrou=True
        if not encontrou:
            erros=erro(erros)
            if erros==6:
                print("Você perdeu")
                break
        
        cont+=letras
        print(t)
    if cont>=tam:
        print("Você descobriu a palavra!")
    return t

def erro(erros):
    erros+=1
    if erros == 1:
        print("---!---\n   o")
    elif erros == 2:
        print("---!---\n   o\n   |")
    elif erros == 3:
        print("---!---\n   o\n  /|")
    elif erros == 4:
        print("---!---\n   o\n  /|\\")
    elif erros == 5:
        print("---!---\n   o\n  /|\\\n  /")
    elif erros == 6:
        print("---!---\n   o\n  /|\\\n  / \\")
    return erros

s=p()
t=" " 
erros=0
texto=palavras[s]
tam=len(texto)
t=linhas(t)
opcao(tam,texto,t)


