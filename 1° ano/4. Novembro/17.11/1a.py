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
        print(linha)
    return cripto

frase=input("Digite uma frase: ")
criptografia(frase)