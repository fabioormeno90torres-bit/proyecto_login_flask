from flask import Flask, render_template, request, redirect, url_for, session
import os

app = Flask(__name__)

# Llave secreta para proteger las sesiones de usuario
app.secret_key = os.environ.get('SECRET_KEY', 'una_llave_secreta_muy_segura')

# Credenciales locales fijas
USUARIO_CORRECTO = "admin"
PASSWORD_CORRECTO = "admin123"

# 1. RUTA DEL LOGIN (PÁGINA RAÍZ)
@app.route('/', methods=['GET', 'POST'])
def login():
    mensaje = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Validar credenciales locales
        if username == USUARIO_CORRECTO and password == PASSWORD_CORRECTO:
            session['usuario'] = username
            return redirect(url_for('dashboard'))
        else:
            mensaje = "Usuario o contraseña incorrectos."

    return render_template('login.html', mensaje=mensaje)

# 2. RUTA DEL DASHBOARD (PROTEGIDA)
@app.route('/dashboard')
def dashboard():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', usuario=session['usuario'])

# 3. RUTA PARA CERRAR SESIÓN
@app.route('/logout')
def logout():
    session.pop('usuario', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    # Usar el puerto que asigne el servidor en la nube o el 5000 por defecto
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)