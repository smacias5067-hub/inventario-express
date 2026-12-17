from flask import Flask, jsonify

app = Flask(__name__)

productos = [
    {"id": 1, "name": "Arroz", "stock": 25},
    {"id": 2, "name": "Aceite", "stock": 10},
    {"id": 3, "name": "Azúcar", "stock": 15}
]


@app.route("/")
def inicio():
    return """
    <h1>Inventario Express</h1>
    <p>Sistema de inventario funcionando correctamente.</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "message": "Sistema de inventario activo"
    })


@app.route("/products")
def listar_productos():
    return jsonify(productos)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)