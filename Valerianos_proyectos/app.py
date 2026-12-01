from flask import Flask, render_template, request, redirect, url_for, session, send_file
from productos import Producto
from pedidos import generar_ticket_txt
from usuarios import cargar_usuarios, guardar_usuario

app = Flask(__name__)
app.secret_key = 'clave_secreta_valerianos'

usuarios_registrados = [
    {"usuario": "admin", "clave": "1234"}
]

inventario = [
    Producto("P01", "Torta de Chocolate", 45.0, 10, "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=500"),
    Producto("P02", "Cheesecake de Fresa", 50.0, 5, "https://images.unsplash.com/photo-1533134242443-d4fd215305ad?w=500"),
    Producto("P03", "Keke de Zanahoria", 30.0, 8, "https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=500"),
    Producto("P04", "Alfajores Artesanales (x6)", 15.0, 20, "https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=500")
]

carrito_compras = []

# --- RUTAS DE AUTENTICACIÓN ---
@app.route('/')
def login():
    if 'usuario_actual' in session:
        if session['usuario_actual'] == 'admin':
            return redirect(url_for('admin_panel'))
        return redirect(url_for('inicio'))
    return render_template('login.html', error=None)

@app.route('/login', methods=['POST'])
def procesar_login():
    user = request.form.get('usuario')
    password = request.form.get('clave')
    
    for u in usuarios_registrados:
        if u["usuario"] == user and u["clave"] == password:
            session['usuario_actual'] = user
            if user == 'admin':
                return redirect(url_for('admin_panel'))
            return redirect(url_for('inicio'))
            
    return render_template('login.html', error="❌ Usuario o contraseña incorrectos.")

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nuevo_usuario = request.form.get('usuario')
        nueva_clave = request.form.get('clave')
        for u in usuarios_registrados:
            if u["usuario"] == nuevo_usuario:
                return render_template('registro.html', error="⚠️ El usuario ya existe.")
        usuarios_registrados.append({"usuario": nuevo_usuario, "clave": nueva_clave})
        return redirect(url_for('login'))
    return render_template('registro.html', error=None)

@app.route('/logout')
def logout():
    session.pop('usuario_actual', None)
    return redirect(url_for('login'))

# --- PANEL DE ADMINISTRACIÓN ---
@app.route('/admin')
def admin_panel():
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
    if session['usuario_actual'] != 'admin':
        return "⚠️ Acceso denegado: No tienes privilegios de administrador.", 403
    return render_template('admin.html', productos=inventario, usuario=session['usuario_actual'])

@app.route('/admin/reabastecer/<string:codigo>', methods=['POST'])
def admin_reabastecer(codigo):
    if 'usuario_actual' not in session or session['usuario_actual'] != 'admin':
        return redirect(url_for('login'))
    
    cantidad_extra = int(request.form.get('cantidad', 10))
    for p in inventario:
        if p.codigo == codigo:
            p.stock += cantidad_extra
            break
    return redirect(url_for('admin_panel'))

# --- RUTAS DEL SITIO WEB MULTIPÁGINA ---
@app.route('/inicio')
def inicio():
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
    return render_template('inicio.html', usuario=session['usuario_actual'])

@app.route('/quienes-somos')
def quienes_somos():
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
    return render_template('quienes_somos.html', usuario=session['usuario_actual'])

@app.route('/productos')
def productos():
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
    return render_template('productos.html', productos=inventario, usuario=session['usuario_actual'])

@app.route('/tienda')
def tienda():
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
    
    total_general = sum(item["precio"] * item["cantidad"] for item in carrito_compras)
    return render_template('tienda.html', productos=inventario, carrito=carrito_compras, total=total_general, usuario=session['usuario_actual'])

@app.route('/contacto')
def contacto():
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
    return render_template('contacto.html', usuario=session['usuario_actual'])

# --- ACCIONES DEL CARRITO ---
@app.route('/agregar/<string:codigo>')
def agregar(codigo):
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
    
    producto_encontrado = None
    for p in inventario:
        if p.codigo == codigo:
            producto_encontrado = p
            break
            
    if producto_encontrado and producto_encontrado.stock > 0:
        en_carrito = False
        for item in carrito_compras:
            if item["producto"] == producto_encontrado.nombre:
                item["cantidad"] += 1
                en_carrito = True
                break
        if not en_carrito:
            carrito_compras.append({
                "producto": producto_encontrado.nombre,
                "precio": producto_encontrado.precio,
                "cantidad": 1
            })
        producto_encontrado.stock -= 1
    return redirect(url_for('tienda'))

@app.route('/quitar/<string:nombre_producto>')
def quitar(nombre_producto):
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
        
    for i, item in enumerate(carrito_compras):
        if item["producto"] == nombre_producto:
            cantidad_en_carrito = item["cantidad"]
            for p in inventario:
                if p.nombre == nombre_producto:
                    p.stock += cantidad_en_carrito
                    break
            carrito_compras.pop(i)
            break
    return redirect(url_for('tienda'))

@app.route('/finalizar', methods=['POST'])
def finalizar():
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
        
    nombre_cliente = request.form.get('nombre_cliente')
    
    if nombre_cliente and carrito_compras:
        total_pagar = sum(item["precio"] * item["cantidad"] for item in carrito_compras)
        nombre_archivo = generar_ticket_txt(nombre_cliente, carrito_compras, total_pagar)
        carrito_compras.clear()
        return send_file(nombre_archivo, as_attachment=True)
        
    return redirect(url_for('tienda'))

@app.route('/reabastecer/<string:codigo>')
def reabastecer(codigo):
    if 'usuario_actual' not in session:
        return redirect(url_for('login'))
    for p in inventario:
        if p.codigo == codigo:
            p.stock += 10
            break
    return redirect(url_for('tienda'))

if __name__ == '__main__':
    app.run(debug=True)