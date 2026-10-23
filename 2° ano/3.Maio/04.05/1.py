import pandas as pd

# 1. Criando os dados
dados = {
    'Aluno': ['Ana', 'Bruno', 'Carla', 'Daniel'],
    'Nota_1': [8.5, 7.0, 9.5, 6.0],
    'Nota_2': [9.0, 8.0, 10.0, 5.5]
}

# 2. Transformando os dados em um DataFrame (Tabela do Pandas)
df = pd.DataFrame(dados)

# 3. Criando uma nova coluna calculada (Média)
df['Média_Final'] = (df['Nota_1'] + df['Nota_2']) / 2

# 4. Filtrando dados (Apenas alunos com média acima de 7)
aprovados = df[df['Média_Final'] >= 7]

print("--- Tabela Completa ---")
print(df)

print("\n--- Alunos aprovados ---")
print(aprovados)

# 5. Exportando para um arquivo CSV (opcional)
df.to_csv('notas_alunos.csv', index=False)