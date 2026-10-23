PRIORIDADES_VALIDAS = ("alta", "media", "baixa")


def registrar_ocorrencia(caminho, bairro, tipo_problema, descricao, prioridade):
    if prioridade.lower() not in PRIORIDADES_VALIDAS:
        print(f"Prioridade inválida. Use uma de: {', '.join(PRIORIDADES_VALIDAS)}.")
        return
    with open(caminho, "a", encoding="utf-8") as f:
        f.write(f"{bairro};{tipo_problema};{descricao};{prioridade.lower()}\n")
    print("Ocorrência registrada com sucesso.")


def listar_ocorrencias(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            linhas = f.readlines()
        if not linhas:
            print("Nenhuma ocorrência registrada.")
            return
        print("\n=== OCORRÊNCIAS ===")
        for i, linha in enumerate(linhas, start=1):
            bairro, tipo, descricao, prioridade = linha.strip().split(";")
            print(f"{i}. [{bairro}] {tipo} — {descricao} (Prioridade: {prioridade})")
    except FileNotFoundError:
        print("Nenhuma ocorrência registrada ainda.")


def filtrar_por_bairro(caminho, bairro):
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            linhas = f.readlines()
    except FileNotFoundError:
        print("Nenhuma ocorrência registrada ainda.")
        return

    resultados = [l for l in linhas if l.strip().split(";")[0].lower() == bairro.lower()]
    if not resultados:
        print(f"Nenhuma ocorrência no bairro '{bairro}'.")
    else:
        print(f"\n=== OCORRÊNCIAS EM {bairro.upper()} ===")
        for linha in resultados:
            _, tipo, descricao, prioridade = linha.strip().split(";")
            print(f"{tipo} — {descricao} (Prioridade: {prioridade})")


def contar_por_prioridade(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            linhas = f.readlines()
    except FileNotFoundError:
        print("Nenhuma ocorrência registrada ainda.")
        return {}

    contagem = {}
    for i, linha in enumerate(linhas, start=1):
        try:
            _, _, _, prioridade = linha.strip().split(";")
            contagem[prioridade] = contagem.get(prioridade, 0) + 1
        except (ValueError, IndexError):
            print(f"Linha {i} mal formatada, ignorada.")
    return contagem


def exportar_prioritarias(caminho, caminho_destino):
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            linhas = f.readlines()
    except FileNotFoundError:
        print("Nenhuma ocorrência registrada ainda.")
        return

    prioritarias = [l for l in linhas if l.strip().split(";")[3] == "alta"]
    with open(caminho_destino, "w", encoding="utf-8") as f:
        f.write("=== OCORRÊNCIAS DE PRIORIDADE ALTA ===\n\n")
        if not prioritarias:
            f.write("Nenhuma ocorrência de alta prioridade.\n")
        for linha in prioritarias:
            bairro, tipo, descricao, _ = linha.strip().split(";")
            f.write(f"Bairro: {bairro} | Tipo: {tipo} | Descrição: {descricao}\n")
    print(f"Ocorrências prioritárias exportadas para '{caminho_destino}'.")


def menu():
    caminho = "ocorrencias.txt"
    while True:
        print("\n[1] Registrar ocorrência")
        print("[2] Listar ocorrências")
        print("[3] Filtrar por bairro")
        print("[4] Resumo por prioridade")
        print("[5] Exportar prioritárias")
        print("[6] Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            bairro = input("Bairro: ")
            tipo = input("Tipo de problema: ")
            descricao = input("Descrição: ")
            prioridade = input("Prioridade (alta/media/baixa): ")
            registrar_ocorrencia(caminho, bairro, tipo, descricao, prioridade)
        elif opcao == "2":
            listar_ocorrencias(caminho)
        elif opcao == "3":
            bairro = input("Bairro a filtrar: ")
            filtrar_por_bairro(caminho, bairro)
        elif opcao == "4":
            resumo = contar_por_prioridade(caminho)
            for prioridade, qtd in resumo.items():
                print(f"{prioridade}: {qtd}")
        elif opcao == "5":
            exportar_prioritarias(caminho, "ocorrencias_prioritarias.txt")
        elif opcao == "6":
            print("Encerrando o programa.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()