from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "ok - gateway"})

# Gateway redirecionando para pedidos
@app.route("/pedido")
def gateway_pedido():
    try:
        response = requests.get("http://pedidos:5000/pedido")
        return jsonify(response.json())
    except Exception as e:
        return {"error": str(e)}

# Gateway redirecionando para estoque
@app.route("/estoque")
def gateway_estoque():
    try:
        response = requests.get("http://estoque:5002/estoque")
        return jsonify(response.json())
    except Exception as e:
        return {"error": str(e)}

# Gateway redirecionando para pagamentos
@app.route("/pagamentos")
def gateway_pagamentos():
    try:
        response = requests.get("http://pagamentos:5001/health")
        return jsonify(response.json())
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)