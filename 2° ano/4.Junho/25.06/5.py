try:
    arquivo = open("lucro.txt", "r", encoding="utf-8")
    primeira_linha = arquivo.readline().strip()
    arquivo.close()
    lucro = float(primeira_linha)
 
    num_socios = int(input("Digite o número de sócios: "))
    resultado = lucro / num_socios
 
    print(f"\nLucro total: R$ {lucro:.2f}")
    print(f"Número de sócios: {num_socios}")
    print(f"Lucro por sócio: R$ {resultado:.2f}")
 
except FileNotFoundError:
    print("Erro: o arquivo 'lucro.txt' não foi encontrado.")
 
except ValueError:
    print("Erro: número não inteiro")
 
except ZeroDivisionError:
    print("Erro: o número de sócios não pode ser zero.")