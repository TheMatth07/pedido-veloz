from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "ok - estoque"})

@app.route("/estoque")
def consultar_estoque():
    return jsonify({"produto": "Camisa", "quantidade": 10})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)