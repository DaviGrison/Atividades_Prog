import sqlite3

BANCO = "jantar.db"


def conectar():
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao

def criar_tabela():
    conexao = conectar()
    conexao.execute(""""
        CREATE TABLE IF NOT EXISTS ingresso  (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            comprador TEXT NOT NULL,
            valor REAL NOT NULL,
            mesa  INTEGER NOT NULL,          
        )
    """)
    conexao.commit()
    conexao.close()

def cadastrar(comprador, valor, mesa):
    conexao = conectar()
    cursor = conexao.execute(
        "INSERT INTO ingresso (comprador, valor, mesa) VALUES (?, ?, ?)",
        (comprador, valor, mesa)
    )
    conexao.commit()
    novo_id = cursor.lastrowid
    conexao.close()
    return novo_id

def listar():
    conexao = conectar()
    linhas = conexao.execute(
        "SELECT * FROM ingresso ORDER BY mesa, comprador"
    ). fetchall()
    conexao.close()
    return [dict(linha) for linha in linhas]

def buscar(id_ingressos):
    conexao = conectar()
    linha = conexao.execute(
        "SELECT * FROM ingresso WHERE id = ?", 
        (id_ingressos)
    ).fetchone()
    conexao.close()
    return dict(linha) if linha else None

def listar_por_mesa(mesa):
    conexao = conectar()
    linhas = conexao.execute(
        "SELECT * FROM ingresso WHERE mesa = ? ORDER BY comprador", (mesa,) 
    ).fetchall()
    conexao.close()
    return [dict(l) for l in linhas]

def resumo():
    conexao = conectar()
    linha = conexao.execute("""
        SELECT COUNT(*) AS quantidade, 
            COALESCE(SUM(valor), 0) AS total
        FROM ingresso
    """).fetchone()
    conexao.close()
    return dict(linha)

def alterar_valor(id_ingresso, novo_valor):
    conexao = conectar()
    cursor = conexao.execute(
        "UPDATE ingresso SET valor = ? WHERE id = ?",
        (novo_valor, id_ingresso)
    )
    conexao.commit()
    mudou = cursor.rowcount > 0
    conexao.close()
    return mudou

def mostrar_tabela(ingressos):
    if not ingressos:
        print("Nenhum ingresso cadastrado.")
        return
    print(f" {'ID':<5} {'COMPRADOR':<10} {'VALOR':>10} MESA")
    print("  " + "  " * 43)
    for ing in ingressos:
        print(f" {ing['id']:<5}{ing['comprador']:<10}"
              f"{ing['valor']:>9.2f} {ing['mesa']:>4}"
              )

def perguntar_numero(pergunta, decimal=False):
    while True:
        texto = input(pergunta).strip().replace(",",".")
        try:
            return float(texto) if decimal else int(texto)
        except ValueError:
            print("Digite um número válido.")

MENU = """
1. LISTAR TODOS
2. LISTAR POR MESA
3. BUSCAR POR ID
4. CADASTRAR
5. ALTERAR VALOR
6. CANCELAR
7. RESUMO
0. SAIR 
"""

def main():
    criar_tabela()

    while True:
        print(MENU)
        opcao = input("Opção: ").strip()

        if opcao == "0":
            print("Até logo")
            break
        elif opcao == "1":
            print()
            mostrar_tabela(listar())
        elif opcao == "2":
            mesa = perguntar_numero("Número da mesa: ")
        elif opcao == "3":
            id_ing = perguntar_numero