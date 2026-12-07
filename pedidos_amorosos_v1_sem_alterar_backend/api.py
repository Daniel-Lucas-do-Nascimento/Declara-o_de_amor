from flask import Flask, request, jsonify
from flask_cors import CORS
from contextlib import redirect_stdout
from io import StringIO

# Integração separada: importa as funções existentes, sem editar seu backend.
from utills import escolha_frases_casamento, escolha

app = Flask(__name__)
CORS(app)

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "mensagem": "API online"})

@app.post("/api/casamento")
def gerar_pedido():
    dados = request.get_json(silent=True) or {}
    nome = str(dados.get("nome", "")).strip()
    if not nome:
        return jsonify({"erro": "Digite o nome da pessoa."}), 400
    # Reutiliza diretamente a função que você já escreveu.
    return jsonify({"nome": nome, "frase": escolha_frases_casamento(nome)})

@app.post("/api/casamento/resposta")
def registrar_resposta():
    dados = request.get_json(silent=True) or {}
    resposta = dados.get("resposta")
    if resposta not in ("sim", "nao"):
        return jsonify({"erro": "Resposta inválida."}), 400
    # Sua função escolha() imprime; capturamos o print sem alterar sua função.
    saida = StringIO()
    with redirect_stdout(saida):
        escolha(1 if resposta == "sim" else 2)
    return jsonify({"mensagem": saida.getvalue().strip()})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
