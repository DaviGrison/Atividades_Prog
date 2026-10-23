import sqlite3

# 1. Conectar ao banco (o arquivo é criado se não existir)
conexao = sqlite3.connect("escola.db")                       # (A)

# 2. Criar a tabela
with conexao:
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS disciplina (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            nome          TEXT    NOT NULL,
            carga_horaria INTEGER NOT NULL
        )
    """)

# 3. CREATE: inserir quatro disciplinas de uma vez
disciplinas = [
    ("Lógica de Programação", 80),
    ("Banco de Dados", 60),
    ("Redes", 40),
    ("Inglês Técnico", 40),
]
with conexao:
    conexao.executemany(                                      # (B)
        "INSERT INTO disciplina (nome, carga_horaria) VALUES (?, ?)",
        disciplinas,
    )

# 4. READ: listar todas
cursor = conexao.execute("SELECT id, nome, carga_horaria FROM disciplina")
for linha in cursor.fetchall():                                # (C)
    print(linha)

# 5. UPDATE: Redes passa a ter 60 horas
with conexao:
    conexao.execute(
        "UPDATE disciplina SET carga_horaria = ? WHERE nome = ?",
        (60, "Redes"),                                            # (D)
    )

# 6. DELETE: excluir Inglês Técnico
with conexao:
    conexao.execute(
        "DELETE FROM disciplina WHERE nome = ?",
        ("Inglês Técnico",),                                            # (E)
    )

# 7. Conferir o resultado e fechar
print("--- Após UPDATE e DELETE ---")
for linha in conexao.execute("SELECT * FROM disciplina"):
    print(linha)
conexao.commit()                                             # (F)