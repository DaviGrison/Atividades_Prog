from flask import Flask, send_from_directory, jsonify 
import os     

from livros import listar_livros

app = Flask(__name__)

@app.route("/")
def index():
    with open("index.html", encoding="utf-8") as f:
        return send_from_directory (os.path.dirname(__file__), "index.html")        

@app.route("/livros")
def listar():
    return jsonify (listar_livros())
                    
if __name__ == "__main__":
    app.run(debug=True)