from flask import Flask, jsonify, send_file

app = Flask(__name__)

# lista de lanches — adicione mais 3 itens
lanche = [
    {"nome": "X-Burguer", "preco": 18.50, "categoria": "Salgado"},
    {"nome": "Cachorro quente", "preco": 20.50, "categoria": "Salgado"},
    {"nome": "Coca Cola", "preco": 6.00, "categoria": "Bebidas"},
    {"nome": "Sorvete sabor chocolate", "preco": 9.00, "categoria": "Doce"},
]

@app.route("/")
def index():
    return send_file("index.html")


# rota que devolve a lista em JSON
@app.route("/lanches")
def listar():
    return jsonify(lanche)

if __name__ == "__main__":
    app.run(debug=True)