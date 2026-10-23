usuario=input("Nome: ")
alternativa=0
valortot=0
while alternativa!=1:
    valor=float(input("Valor: "))
    valortot=valortot+valor
    print("Valor total: ",valortot)
    alternativa=int(input("Deseja finalizar a compra? 1 - Sim 2 - Não"))
print("Formas de pagamento:")
print("1 - À vista no dinheiro: 10% de desconto")
print("2 - À vista no cartão de débito: 7% de desconto")
print("3 - Em uma vez no cartão de crédito: 3% de desconto")
print("4 - Em duas ou 3 vezes no cartão de crédito: 1% de desconto")
print("5 - Em duas ou 3 vezes no boleto/carnê: 5% de acréscimo")
pag=int(input("Digite aqui: "))    
if pag==1:
    valorfinal=valortot-(valortot*0.10)
elif pag==2:
    valorfinal=valortot-(valortot*0.07)
elif pag==3:
    valorfinal=valortot-(valortot*0.03)
elif pag==4:
    valorfinal=valortot-(valortot*0.01)
elif pag==5:
    valorfinal=valortot+(valortot*0.05)
arq=open("compras.txt","a")
arq.write("----------------------------------------\n")
arq.write(usuario + "\n")
arq.write("Valor total: " + str(valortot) + "\n")
arq.write("Opção de pagamento: " + str(pag) + "\n")
arq.write("Valor final: " + str(valorfinal) + "\n")