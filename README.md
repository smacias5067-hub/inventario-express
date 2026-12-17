# Inventario Express

## Descripción

Inventario Express es una aplicación web sencilla desarrollada con Python y Flask. Su finalidad es simular un sistema de inventario que permite consultar el estado del servicio y visualizar una lista de productos.

## Tecnologías utilizadas

- Python.
- Flask.
- Pytest.
- Docker.
- Jenkins.
- GitHub.

## Funcionalidades

- Página principal del sistema.
- Consulta del estado mediante el endpoint `/health`.
- Visualización de productos mediante el endpoint `/products`.

## Ejecución

Para instalar las dependencias:

`pip install -r requirements.txt`

Para ejecutar la aplicación:

`python -m src.app`

Para ejecutar las pruebas:

`python -m pytest -v`

La aplicación utiliza el puerto 5000.