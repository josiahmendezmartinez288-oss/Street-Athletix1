from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 1. LA RUTA INICIAL: Ahora es el Login
@app.route('/')
def login():
    return render_template('login.html')

# 2. PROCESO DE LOGIN: Recibe los datos del formulario
@app.route('/login', methods=['POST'])
def auth():
    username = request.form.get('username')
    password = request.form.get('password')
    
    # Validación simple (admin / 1234)
    if username == 'admin' and password == '1234':
        return redirect(url_for('index'))
    else:
        # Si falla, regresa al login con un mensaje (opcional)
        return render_template('login.html', error="Acceso Denegado")

# 3. RUTA DEL INDEX (Página Principal)
@app.route('/index')
def index():
    return render_template('index.html')

# 4. RUTA DE LA TIENDA
@app.route('/tienda')
def tienda():
    return render_template('tienda.html')

# 5. RUTA DE DEPORTES (Categorías)
@app.route('/deportes')
def deportes():
    return render_template('deportes.html')

# 6. RUTAS DE DISCIPLINAS ESPECÍFICAS
@app.route('/basquetbol')
def basquetbol():
    return render_template('basquetbol.html')

@app.route('/running')
def running():
    return render_template('running.html')

@app.route('/gym')
def gym():
    return render_template('gym.html')

# 7. RUTA DEL CARRITO
@app.route('/carrito')
def carrito():
    return render_template('carrito.html')

# 8. RUTA DE CONTACTO
@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

if __name__ == '__main__':
    app.run(debug=True)