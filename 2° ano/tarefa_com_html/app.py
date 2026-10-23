# ─────────────────────────────────────────────────────────────────────
# app.py  —  servidor Flask que expõe o organizador_datas_completo.py
#            como uma API web.
#
# COMO RODAR:
#   1. pip install flask
#   2. python app.py
#   3. Abra o navegador em http://localhost:5000
# ─────────────────────────────────────────────────────────────────────

from flask import Flask, jsonify, request, send_from_directory, Response
from datetime import date
import io, csv, os

# ── cria o servidor Flask ─────────────────────────────────────────────
# static_folder diz onde ficam os arquivos HTML/CSS/JS
app = Flask(__name__)#, static_folder="static")

# ── lista global de tarefas ───────────────────────────────────────────
# substitui a lista `tarefas = []` do código original
# fica na memória enquanto o servidor estiver rodando
tarefas = []


# ─────────────────────────────────────────────────────────────────────
# FUNÇÕES AUXILIARES
# (mesma lógica do código original, só não usam input/print)
# ─────────────────────────────────────────────────────────────────────

def calcular_status(data_tarefa):
    hoje = date.today()
    dias = (data_tarefa - hoje).days
    if dias < 0:
        return "ATRASADA"
    elif dias == 0:
        return "HOJE"
    else:
        return f"Faltam {dias} dias"


def tarefa_para_dict(t):
    """Converte um dicionário de tarefa para JSON-friendly.
       O objeto date não é serializado por padrão — convertemos para string."""
    return {
        "Tarefa":       t["nome"],
        "Categoria":  t["categoria"],
        "Prioridade": t["prioridade"],
        "Data":       t["data"].strftime("%d/%m/%Y"),
        "Status":     calcular_status(t["data"])
    }


# ─────────────────────────────────────────────────────────────────────
# ROTA /  —  entrega o arquivo HTML ao navegador
# ─────────────────────────────────────────────────────────────────────
@app.route("/")
@app.route("/index.html")
def index():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    return send_from_directory(base_dir, 'index.html')
    #return send_from_directory("static", "index.html")



# ─────────────────────────────────────────────────────────────────────
# GET /tarefas  —  equivale a listar_tarefas()
# ─────────────────────────────────────────────────────────────────────
@app.route("/tarefas", methods=["GET"])
def listar():
    ordenadas = sorted(tarefas, key=lambda t: t["data"])
    return jsonify([tarefa_para_dict(t) for t in ordenadas])


# ─────────────────────────────────────────────────────────────────────
# POST /tarefas  —  equivale a adicionar_tarefa()
# ─────────────────────────────────────────────────────────────────────
@app.route("/tarefas", methods=["POST"])
def adicionar():
    dados = request.get_json()          # lê o JSON enviado pelo JavaScript

    try:
        # divide a data — mesma lógica do split("/") original
        partes = dados["data"].split("/")
        dia    = int(partes[0])
        mes    = int(partes[1])
        ano    = int(partes[2])
        data_entrega = date(ano, mes, dia)

        # cria o dicionário da tarefa — igual ao original
        tarefa = {
            "nome":       dados["nome"],
            "categoria":  dados["categoria"],
            "prioridade": int(dados["prioridade"]),
            "data":       data_entrega
        }

        tarefas.append(tarefa)
        return jsonify({"ok": True}), 201

    except Exception as e:
        return jsonify({"erro": str(e)}), 400


# ─────────────────────────────────────────────────────────────────────
# DELETE /tarefas/<nome>  —  equivale a remover_tarefa()
# ─────────────────────────────────────────────────────────────────────
@app.route("/tarefas/<nome>", methods=["DELETE"])
def remover(nome):
    antes = len(tarefas)
    # remove todas as tarefas com aquele nome (sem distinção de maiúsculas)
    tarefas[:] = [t for t in tarefas if t["nome"].lower() != nome.lower()]
    removeu = len(tarefas) < antes
    return jsonify({"ok": removeu})


# ─────────────────────────────────────────────────────────────────────
# GET /tarefas/urgentes  —  equivale a ver_urgentes()
# ─────────────────────────────────────────────────────────────────────
@app.route("/tarefas/urgentes", methods=["GET"])
def urgentes():
    filtradas = [t for t in tarefas if t["prioridade"] == 1]
    ordenadas = sorted(filtradas, key=lambda t: t["data"])
    return jsonify([tarefa_para_dict(t) for t in ordenadas])

# ─────────────────────────────────────────────────────────────────────
# GET /tarefas/exportar  —  equivale a salvar o CSV
# ─────────────────────────────────────────────────────────────────────
@app.route("/tarefas/exportar", methods=["GET"])
def exportar():
    if not tarefas:
        return jsonify({"erro": "Nenhuma tarefa para exportar"}), 404

    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Data", "Tarefa", "Categoria", "Prioridade"])

    ordenadas = sorted(tarefas, key=lambda t: t["data"])
    for t in ordenadas:
        writer.writerow([
            t["data"].strftime("%d/%m/%Y"),
            t["nome"],
            t["categoria"],
            t["prioridade"],
            calcular_status(t["data"])
        ])

    return Response(
        buf.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=tarefas.csv"}
    )


# ─────────────────────────────────────────────────────────────────────
# inicia o servidor
# ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
