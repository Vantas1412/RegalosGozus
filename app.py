from flask import Flask, jsonify, request, render_template, session
import UsuarioController as uc
import OrganizacionController as oc  # Tu controlador de organización
import datetime as dt
app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_muy_segura_aqui_123'  # Cambia esto en producción

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')




@app.route('/login', methods=['POST'])
def login():
    """Endpoint de login que verifica usuario y contraseña"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        # Buscar usuario
        user = uc.obtener_usuario_por_nombre(username)
        
        if user and user['Contraseña'] == password:
            # Guardar en sesión
            session['user_id'] = user['id']
            session['username'] = user['Nombre']
            
            return jsonify({
                "success": True,
                "user": {
                    "id": user['id'],
                    "Nombre": user['Nombre'],
                    "Contraseña": user['Contraseña'],
                    "Cambio": user['Cambio']
                }
            }), 200
        else:
            return jsonify({"message": "Credenciales incorrectas"}), 401
    except Exception as e:
        return jsonify({"message": f"Error en el servidor: {str(e)}"}), 500

@app.route('/api/prueba', methods=['GET'])
def prueba():
    return jsonify({"message": "¡Prueba Gozu!"}), 200

@app.route('/api/gift/<nombre>', methods=['GET'])
def get_gift_assignment(nombre):
    """Obtiene la asignación de regalo para un usuario"""
    try:
        # Obtener el año actual (puedes cambiarlo según necesites)
        año_actual = dt.datetime.now().year
        
        # Buscar a quién debe regalar esta persona
        asignacion = oc.obtener_destinatario_regalo(nombre, año_actual)
        
        if asignacion:
            return jsonify({
                "success": True,
                "regala": asignacion['regala'],
                "regalado": asignacion['regalado'],
                "año": asignacion['año']
            }), 200
        else:
            return jsonify({
                "success": False,
                "message": "No se encontró asignación"
            }), 404
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Error: {str(e)}"
        }), 500

@app.route('/api/change-password', methods=['POST'])
def change_password():
    """Cambia la contraseña de un usuario y actualiza el campo Cambio a True"""
    try:
        data = request.get_json()
        user_id = data.get('userId')
        new_password = data.get('newPassword')
        
        if not user_id or not new_password:
            return jsonify({"message": "Datos incompletos"}), 400
        
        # Actualizar contraseña y campo Cambio
        resultado = uc.editar_usuario(
            user_id, 
            nueva_contraseña=new_password
        )
        
        # Actualizar el campo Cambio a True (asumiendo que tienes este campo)
        # Si no lo tienes en el controlador, agrégalo
        if resultado:
            # Aquí deberías tener una función para actualizar el campo Cambio
            # Por ejemplo: uc.actualizar_cambio(user_id, True)
            return jsonify({
                "success": True,
                "message": "Contraseña actualizada"
            }), 200
        else:
            return jsonify({
                "success": False,
                "message": "Error al actualizar"
            }), 500
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Error: {str(e)}"
        }), 500

@app.route('/logout', methods=['POST'])
def logout():
    """Cierra la sesión del usuario"""
    session.clear()
    return jsonify({"success": True}), 200

if __name__ == '__main__':
    app.run(debug=True)