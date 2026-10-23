'''LISTA DE FILMES COM SUAS CATEGORIAS'''
filmes = [
    {"titulo": "Interestelar",              "genero": "Ficção Científica", "ano": 2014, "nota": 9.0},
    {"titulo": "Parasita",                  "genero": "Drama",             "ano": 2019, "nota": 8.6},
    {"titulo": "Coringa",                   "genero": "Drama",             "ano": 2019, "nota": 8.4},
    {"titulo": "Homem-Aranha: Aranhaverso", "genero": "Animação",          "ano": 2018, "nota": 8.4},
    {"titulo": "Oppenheimer",               "genero": "Drama",             "ano": 2023, "nota": 8.3},
    {"titulo": "Avatar",                    "genero": "Ficção Científica", "ano": 2009, "nota": 7.8},
]


def listar_filmes():
    """Retorna todos os filmes ordenados por nota (maior primeiro)."""
    return sorted(filmes, key=lambda f: f["nota"], reverse=True)


def buscar_por_genero(genero):
    """Retorna apenas os filmes do gênero informado."""
    return [f for f in filmes if f["genero"].lower() == genero.lower()]
