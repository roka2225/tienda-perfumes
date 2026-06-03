from flask import Flask, render_template, request, session, jsonify

app = Flask(__name__)
app.secret_key = "clave_secreta_para_perfumes"

# ========== PRODUCTOS CON IMÁGENES ==========
productos = [
    {"id": 1, "nombre": "Sauvage", "precio": 89.99, "descripcion": "Amaderado, intenso y seductor", "categoria": "hombre", "imagen": "https://fimgs.net/mdimg/perfume/375x500.15535.jpg"},
    {"id": 2, "nombre": "La Vie Est Belle", "precio": 79.99, "descripcion": "Suave, romántico y floral", "categoria": "mujer", "imagen": "https://fimgs.net/mdimg/perfume/375x500.10396.jpg"},
    {"id": 3, "nombre": "Light Blue", "precio": 69.99, "descripcion": "Fresco, energizante y cítrico", "categoria": "unisex", "imagen": "https://fimgs.net/mdimg/perfume/375x500.3229.jpg"},
    {"id": 4, "nombre": "Tobacco Vanille", "precio": 129.99, "descripcion": "Exclusivo, elegante y duradero", "categoria": "hombre", "imagen": "https://fimgs.net/mdimg/perfume/375x500.13814.jpg"},
    {"id": 5, "nombre": "Good Girl", "precio": 74.99, "descripcion": "Dulce, cálido y reconfortante", "categoria": "mujer", "imagen": "https://fimgs.net/mdimg/perfume/375x500.22594.jpg"},
    {"id": 6, "nombre": "Baccarat Rouge 540", "precio": 99.99, "descripcion": "Misterioso, apasionado y único", "categoria": "unisex", "imagen": "https://fimgs.net/mdimg/perfume/375x500.39788.jpg"},
    {"id": 7, "nombre": "Acqua di Giò", "precio": 64.99, "descripcion": "Marino, fresco y revitalizante", "categoria": "hombre", "imagen": "https://fimgs.net/mdimg/perfume/375x500.585.jpg"},
    {"id": 8, "nombre": "Si", "precio": 84.99, "descripcion": "Femenino, elegante y romántico", "categoria": "mujer", "imagen": "https://fimgs.net/mdimg/perfume/375x500.17984.jpg"},
    {"id": 9, "nombre": "Bleu de Chanel", "precio": 99.99, "descripcion": "Aromático, sofisticado y versátil", "categoria": "hombre", "imagen": "https://fimgs.net/mdimg/perfume/375x500.15655.jpg"},
    {"id": 10, "nombre": "Black Opium", "precio": 89.99, "descripcion": "Oscuro, adictivo y moderno", "categoria": "mujer", "imagen": "https://fimgs.net/mdimg/perfume/375x500.19385.jpg"},
]

@app.route('/')
def index():
    destacados = productos[:6]
    return render_template('index.html', productos=destacados, todos_los_productos=productos)

@app.route('/productos')
def productos_page():
    return render_template('productos.html', productos=productos)

@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

@app.route('/api/carrito/agregar', methods=['POST'])
def agregar_carrito():
    data = request.json
    producto_id = data.get('id')
    
    producto = next((p for p in productos if p["id"] == producto_id), None)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
    
    carrito = session.get('carrito', [])
    
    for item in carrito:
        if item["id"] == producto_id:
            item["cantidad"] += 1
            break
    else:
        carrito.append({
            "id": producto["id"],
            "nombre": producto["nombre"],
            "precio": producto["precio"],
            "imagen": producto["imagen"],
            "cantidad": 1
        })
    
    session['carrito'] = carrito
    session.modified = True
    
    return jsonify({"success": True, "total_items": len(carrito)})

@app.route('/api/carrito/eliminar', methods=['POST'])
def eliminar_carrito():
    data = request.json
    producto_id = data.get('id')
    
    carrito = session.get('carrito', [])
    carrito = [item for item in carrito if item["id"] != producto_id]
    
    session['carrito'] = carrito
    session.modified = True
    
    return jsonify({"success": True})

@app.route('/carrito')
def ver_carrito():
    carrito = session.get('carrito', [])
    total = sum(item["precio"] * item["cantidad"] for item in carrito)
    return render_template('carrito.html', carrito=carrito, total=total)

@app.route('/finalizar-compra', methods=['POST'])
def finalizar_compra():
    nombre = request.form.get('nombre')
    carrito = session.get('carrito', [])
    
    if not carrito:
        return render_template('carrito.html', carrito=carrito, total=0, error="Carrito vacío")
    
    total = sum(item["precio"] * item["cantidad"] for item in carrito)
    
    session['carrito'] = []
    session.modified = True
    
    return render_template('confirmacion.html', nombre=nombre, total=total)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)