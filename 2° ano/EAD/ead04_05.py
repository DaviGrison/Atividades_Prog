import pandas as pd

informacoes = {
    'Lojas': ['Bar do G', 'Mercado Livre', 'Livraria Gobbi'],
    'Album': [24.90, 21.90, 26.67],
    'Pacotinho': [7.00, 7.50, 6.67]
}

df = pd.DataFrame(informacoes)

df['Total'] = df['Album'] + (df['Pacotinho'] * 140)

print("--- Tabela preços álbum da copa do mundo ---")
print(df)