# livros.py
# Este arquivo já está pronto — não mexa neste código.

livros = [
    {"titulo": "O Senhor dos Anéis",  "autor": "J.R.R. Tolkien", "ano": 1954},
    {"titulo": "Harry Potter",         "autor": "J.K. Rowling",   "ano": 1997},
    {"titulo": "O Hobbit",             "autor": "J.R.R. Tolkien", "ano": 1937},
    {"titulo": "Percy Jackson",        "autor": "Rick Riordan",   "ano": 2005},
]

def listar_livros():
    """Retorna todos os livros ordenados por ano."""
    return sorted(livros, key=lambda l: l["ano"])