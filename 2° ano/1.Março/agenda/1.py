#importamos a biblioteca de datas
from datetime import date

#vetor criado para armazenar as tarefas
tarefas = []

#def de adicionar tarefas
def adt():
    #começo pedindo nome da tarefa, data, prioridade e categoria
    nome=input("Nome da tarefa: ")
    dt=input("Data(dd/mm/aa): ")
    prioridade = int(input("Qual a prioridade: 1-Menos urgente 2-Média urgência 3-Urgência"))
    categoria = int(input("Qual a categoria: 1- Escolar 2- Pessoal 3- Trabalho"))
    #passando o valor para string
    if categoria == 1:
        categoria = "Escolar"
    elif categoria == 2:
        categoria = "Pessoal"
    elif categoria == 3:
        categoria = "Trabalho"
    #aqui, usamos o .split para remover a barra na hora de armazenar a data. os dias, meses e anos são armazenados no vetor partes
    partes=dt.split('/')
    dia=int(partes[0])
    mes=int(partes[1])
    ano=int(partes[2])
    #aqui informamos para o programa organizar os valores colocados como dias e não como strings
    de=date(ano,mes,dia)
    #biblioteca criada para armazenar todas as informações de uma tarefa específica
    tarefa = {
        "nome": nome,
        "data": de,
        "prioridade": prioridade,
        "categoria": categoria
    }
    #em seguida, o vetor tarefas pega os valores da biblioteca tarefas
    tarefas.append(tarefa)
    print("Tarefa adicionada! ")

#Função criada para retornar ao def seguinte a data solicitada
def cd(tarefa):
    return tarefa["data"], 

def cat(tarefa):
    return tarefa["categoria"]


def listar_tarefas():
    #funcão da biblioteca datetime que atualiza a data atual para o programa
    hoje = date.today()
    #este parâmetro organiza as tarefas com as datas trazidas pela key=cd
    ordenadas = sorted(tarefas, key=cd)
    #Escolha do que quer ordenar
    escolha=int(input('''Escolha o que você quer ordenar:
    1 - Por Prioridade
    2 - Categoria
    Escolha:'''))
    #se ele escolheu 1:
    if escolha == 1:                      
        print("\nTAREFAS: ")
        # laço para percorrer a lista ordenada, numerando cada tarefa
        for i, t in enumerate(ordenadas, start=1):
            #valor para saber quantos dias faltam para a tarefa. pega a data da tarefa e diminui pelo dia de hoje
            dias = (t["data"] - hoje).days
            #testes de acordo com a quantidade de dias que faltam para a tarefa ser realizada
            if dias < 0:
                status = 'ATRASADA'
            elif dias == 0:
                status = 'HOJE'
            else:
                status = f"FALTAM {dias} dias"
                print(
                f"{i}. {t['data'].strftime('%d/%m/%Y')} - {t['nome']} - Categoria: {t['categoria']} -Prioridade: {t['prioridade']} - {status}"
            )
    #se ele escolheu 2
    elif escolha == 2:
        print("\nTAREFAS POR CATEGORIA: ")
        #crio um vetor para as categorias
        categorias = ["Escolar", "Pessoal", "Trabalho"]
        #Loop para percorrer cada categoria na lista
        for cat in categorias:
            print(f"\n{cat}:")
            #crio essa variável encontrou para retornar ao programa caso tenha tarefas em determinada categoria ou não
            encontrou = False
            #enumero cada tarefa
            for i, t in enumerate(tarefas, start=1):
                #se a categoria for igual a categoria da chave, ele printa o nome da tarefa e a data e da verdadeiro na variável encontrou
                if t["categoria"] == cat:
                    print(f"  {i}. {t['nome']} - {t['data'].strftime('%d/%m/%y')}")
                    encontrou = True
            #se não encontrou ele printa nenhuma
            if not encontrou:
                print("nenhuma")
   
def remover_tarefa():
    #começo com o listar tarefas para o usuário saber quais tarefas ele tem
    listar_tarefas()
    indice = int(input("Digite qual tarefa deseja remover: "))
    #se o indice for maior ou igual a 1 e menor ou igual ao número de tarefas, ele remove a tarefa desejada com .pop
    if 1 <= indice <= len(tarefas):
        remover = tarefas.pop(indice - 1)
        print(f"Tarefa '{remover['nome']}' removida.")
    else:
        print("Objeto inválido")
def menu():
    #função do menu do programa
    while True:
        print("\n1-Adicionar")
        print("\n2-Listar")
        print("\n3-Remover tarefa")
        print("\n0-Sair")
        #variável de escolha
        op=int(input("Escolha: "))
        #verificação de qual opção foi escolhida e, para cada opção é direcionado para sua respectiva função
        if op==1:
            adt()
        elif op==2:
            listar_tarefas()
        elif op==3:
            remover_tarefa()
        elif op==0:
            break

#programa principal. roda apenas o menu.
menu()