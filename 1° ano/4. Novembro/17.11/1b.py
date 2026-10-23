def criptografia(frase):
    cripto=[]
    v=[]
    for l in range(len(frase)):
        v=[]
        for c in range(10):
            pos=l*10+c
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
        for i in range(len(linha)):
            d.append(linha[i])
    print("Descriptografada: ")
    print(d)
    return d
frase=("Python melhor linguagem de programação!!!")
cripto=criptografia(frase)
descriptografar(cripto)