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
width=0.3
plt.bar(nprod,preco,width,color="red")
plt.title("Vendas de Produtos")
plt.xlabel("Número do Produto")
plt.ylabel("Preço")
plt.show()