from flask import Flask, jsonify, request
import random

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "ok - pagamentos"})

@app.route("/pagamento", methods=["POST"])
def processar_pagamento():
    dados = request.json

    # Simulação de aprovação (80% de chance)
    aprovado = random.random() < 0.8

    if aprovado:
        return jsonify({
            "status": "aprovado",
            "valor": dados.get("valor"),
            "mensagem": "Pagamento aprovado!"
        })
    else:
        return jsonify({
            "status": "recusado",
            "valor": dados.get("valor"),
            "mensagem": "Pagamento recusado."
        })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)