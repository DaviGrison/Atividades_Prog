#importo a biblioteca datetime 
from datetime import date

#cria o vetor das tarefas
tarefas = []

#ele criou uma biblioteca para categorias. Facilita muito para classificar as categorias em relação ao meu código.
CATEGORIAS = {
    1: "Escolar",
    2: "Pessoal",
    3: "Trabalho"
}

def adicionar_tarefa():
    nome = input("Nome da tarefa: ")
    dt = input("Data (dd/mm/aa): ")
    prioridade = int(input("Prioridade: 1-Menos urgente 2-Média 3-Urgente: "))
    #o chat colocou o .get para evitar de dar erro, pois no meu código, se eu colocasse outro número que não fosse correto ia dar erro no código. Assim evita o erro e diminui o número de testes e linhas
    categoria = CATEGORIAS.get(int(input("Categoria: 1-Escolar 2-Pessoal 3-Trabalho: ")), "Desconhecida")

    #otimização da transformação da string em numero. ao invés de colocar cada valor de dia, mes e ano passo a passo no vetor, a função map() faz isso
    dia, mes, ano = map(int, dt.split('/'))
    data_tarefa = date(ano, mes, dia)

    tarefa = {
        "nome": nome,
        "data": data_tarefa,
        "prioridade": prioridade,
        "categoria": categoria
    }

    tarefas.append(tarefa)
    print("Tarefa adicionada!")

def listar_tarefas():
    #fez um teste caso não tenha tarefas, coisa que eu não tinha feito
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    hoje = date.today()

    escolha = int(input("""
        Escolha como ordenar:
        1 - Prioridade
        2 - Categoria
        Escolha: """))

    if escolha == 1:
        #ele tirou a minha função de cd que eu usava pra chave e colocou direto aqui no sorted, atribuindo prioridade e data
        ordenadas = sorted(tarefas, key=lambda t: (t["prioridade"], t["data"]))

        print("\nTAREFAS:")
        for i, t in enumerate(ordenadas, 1):
            dias = (t["data"] - hoje).days

            if dias < 0:
                status = "ATRASADA"
            elif dias == 0:
                status = "HOJE"
            else:
                status = f"FALTAM {dias} dias"

            print(f"{i}. {t['data'].strftime('%d/%m/%Y')} - {t['nome']} - Categoria: {t['categoria']} - Prioridade: {t['prioridade']} - {status}")

    elif escolha == 2:
        print("\nTAREFAS POR CATEGORIA:")
        #.values serve para retornar os valores da lista
        for categoria in CATEGORIAS.values():
            print(f"\n{categoria}:")
            #cria uma lista só com tarefas específicas daquela tarefa
            encontradas = [t for t in tarefas if t["categoria"] == categoria]

            if not encontradas:
                print("  nenhuma")
            else:
                for i, t in enumerate(encontradas, 1):
                    print(f"  {i}. {t['nome']} - {t['data'].strftime('%d/%m/%y')}")

def remover_tarefa():
    listar_tarefas()

    indice = int(input("Digite qual tarefa deseja remover: "))

    if 1 <= indice <= len(tarefas):
        removida = tarefas.pop(indice - 1)
        print(f"Tarefa '{removida['nome']}' removida.")
    else:
        print("Índice inválido")

def menu():
    while True:
        print("""
        1 - Adicionar
        2 - Listar
        3 - Remover tarefa
        4 - Salvar tarefas
        0 - Sair
        """)

        op = int(input("Escolha: "))

        if op == 1:
            adicionar_tarefa()
        elif op == 2:
            listar_tarefas()
        elif op == 3:
            remover_tarefa()
        elif op == 4:
            salvar_tarefas()
        elif op == 0:
            break
        else:
            print("Opção inválida")

def salvar_tarefas():
    if len(tarefas) == 0:
        print("Nenhuma tarefa para salvar.")
        return
    arquivo = open("tarefas.txt", "w", encoding="utf-8")

    for t in tarefas:
        linha = f"{t['nome']} | {t['categoria']} | {t['prioridade']}"
        arquivo.write(linha)
    arquivo.close()
    print("Tarefas salvas em tarefas.txt!!!")
menu()