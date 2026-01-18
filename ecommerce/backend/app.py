from flask import Flask, jsonify, send_from_directory
import os

app = Flask(__name__, static_folder='../frontend/static')

# Ruta para servir la página principal
@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

# Ruta para servir los archivos estáticos (CSS, JS, imágenes)
@app.route('/static/<path:path>')
def serve_static(path):
    return send_from_directory('../frontend/static', path)

# Ruta de la API para obtener los productos
@app.route('/api/products')
def get_products():
    products = [
        {
            "id": 1,
            "name": "Zapatillas de Running",
            "price": 89.99,
            "image": "https://via.placeholder.com/250"
        },
        {
            "id": 2,
            "name": "Camiseta Deportiva",
            "price": 29.99,
            "image": "https://via.placeholder.com/250"
        },
        {
            "id": 3,
            "name": "Pantalones Cortos",
            "price": 39.99,
            "image": "https://via.placeholder.com/250"
        },
        {
            "id": 4,
            "name": "Sudadera con Capucha",
            "price": 59.99,
            "image": "https://via.placeholder.com/250"
        }
    ]
    return jsonify(products)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
