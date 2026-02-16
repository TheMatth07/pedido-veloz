from flask import Flask, jsonify
import os
import psycopg2
import requests

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/pedido")
def pedido():
    try:
        # Simulando um pedido
        pedido_info = {
            "id": 1,
            "produto": "Camisa",
            "quantidade_solicitada": 2,
            "valor": 100
        }

        # 🔹 1. Consultar estoque
        estoque_response = requests.get("http://estoque:5002/estoque")
        estoque_info = estoque_response.json()

        if estoque_info["quantidade"] < pedido_info["quantidade_solicitada"]:
            return jsonify({
                "pedido": pedido_info,
                "estoque": estoque_info,
                "status_final": "Estoque insuficiente"
            })

        # 🔹 2. Processar pagamento
        pagamento_response = requests.post(
            "http://pagamentos:5001/pagamento",
            json={"valor": pedido_info["valor"]}
        )

        pagamento_info = pagamento_response.json()

        if pagamento_info["status"] == "aprovado":
            status_final = "Pedido confirmado"
        else:
            status_final = "Pagamento recusado - Pedido cancelado"

        return jsonify({
            "pedido": pedido_info,
            "estoque": estoque_info,
            "pagamento": pagamento_info,
            "status_final": status_final
        })

    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)