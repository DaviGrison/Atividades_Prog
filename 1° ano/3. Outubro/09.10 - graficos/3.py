import matplotlib.pyplot as plt
preco=[]
quant=[]
nprod=[]
for i in range(5):
    p=float(input("Preço do produto: "))
    q=int(input("Quantidade vendida: "))
    preco.append(p)
    quant.append(q)
    nprod.append(i+1)
plt.plot(preco,nprod,'g+--')
plt.title("Vendas de Produtos")
plt.grid(True)
plt.xlabel("Número do Produto")
plt.ylabel("Preço")
plt.show()