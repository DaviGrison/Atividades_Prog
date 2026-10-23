def criptografia(frase):
    cripto=[]
    v=[]
    larg=5
    linhas=(len(frase)+larg-1)//larg
    for c in range(len(frase)):
        v=[]
        for l in range(5):
            pos=l*larg+c
            if pos<len(frase):
                v.append(frase[pos])
            else:
                v.append(" ")
        cripto.append(v)
    for linha in cripto:
        print("Criptografado: ")
        print(linha)
    return cripto

def descriptografar(cripto):
    d=[]
    for linha in cripto:
        for c in linha:
            d.append(c)
    texto=d
    print("Descriptografada: ")
    print(texto)
    return texto
frase=("Python melhor linguagem de programação!!!")
cripto=criptografia(frase)
descriptografar(cripto)