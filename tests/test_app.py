from src.app import app

def test_inicio():
    cliente = app.test_client()
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert b"Inventario Express" in respuesta.data


def test_health():
    cliente = app.test_client()
    respuesta = cliente.get("/health")

    assert respuesta.status_code == 200

    datos = respuesta.get_json()

    assert datos["status"] == "ok"
    assert datos["message"] == "Sistema de inventario activo"


def test_products():
    cliente = app.test_client()
    respuesta = cliente.get("/products")

    assert respuesta.status_code == 200

    productos = respuesta.get_json()

    assert len(productos) == 3
    assert productos[0]["name"] == "Arroz"