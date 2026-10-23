from flask import Flask, jsonify, send_file
from filmes import filmes

app = Flask(__name__)

@app.route("/")
def index():
    return send_file("index.html")


# rota que devolve a lista em JSON
@app.route("/filmes")
def listar_filmes():
    return jsonify(filmes)

if __name__ == "__main__":
    app.run(debug=True)