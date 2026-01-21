from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

# Configure MySQL database connection
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'crud_ejemplo'

mysql = MySQL(app)

#aqui defino la ruta principal
#ruta para ver los usuarios
#defino la ruta para agregar usuarios a la base de datos
#defino la ruta para eliminar usuarios de la base de datos
#defino el renderizado de la plantilla HTML (index html)
@app.route('/')
def index():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', usuarios=data)

@app.route('/add_usuario', methods=['POST'])

def add_usuario():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        conn = mysql.connect()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (nombre, correo) VALUES (%s, %s)", (nombre, correo))
        mysql.connection.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('index'))
    
#esta ruta edita un usuario de la base de datos
@app.route('/edit_usuario/<id>', methods=['POST', 'GET'])

def edit_usuario(id):
    conn = mysql.connect()
    cursor = conn.cursor()
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        cursor.execute("UPDATE usuarios SET nombre=%s, correo=%s WHERE id=%s", (nombre, correo, id))
        mysql.connection.commit()
        return redirect(url_for('index'))
    else:
        cursor.execute("SELECT * FROM usuarios WHERE id=%s", (id,))
        data = cursor.fetchone()
        cursor.close()
        conn.close()
        return render_template('edit_usuario.html', usuario=data)

#esta ruta elimina un usuario de la base de datos

@app.route('/delete_usuario/<id>')
def delete_usuario(id):
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id=%s", (id,))
    mysql.connection.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
    
# Explicacion del codigo:
# 1. Se importa Flask y las extensiones necesarias. 
# 2. Se configura la conexion a la base de datos MySQL.
# 3. Se definen las rutas para ver, agregar, editar y eliminar usuarios.
# 4. Se utiliza render_template para renderizar las plantillas HTML.

#sacado de: https://www.youtube.com/watch?v=QS2uiRedr1U

#Yamdevs youtube channel