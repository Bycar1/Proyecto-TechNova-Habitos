import os
import time
from flask import Flask, request, jsonify, render_template
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host=os.environ.get('DB_HOST'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME')
        )
        return connection
    except Error as e:
        print(f"Error de BD: {e}")
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/habitos', methods=['POST'])
def crear_habito():
    data = request.json
    usuario_id = 1 
    nombre = data.get('nombre')
    frecuencia = data.get('frecuencia')
    meta = data.get('meta')

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        sql = "INSERT INTO habitos (usuario_id, nombre, frecuencia, meta) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (usuario_id, nombre, frecuencia, meta))
        conn.commit()
        return jsonify({"mensaje": "Hábito creado exitosamente"}), 201
    finally:
        cursor.close()
        conn.close() 

@app.route('/api/cumplimientos', methods=['POST'])
def registrar_cumplimiento():
    data = request.json
    habito_id = data.get('habito_id')
    fecha = data.get('fecha')
    
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        sql_insert = "INSERT INTO cumplimientos (habito_id, fecha) VALUES (%s, %s)"
        cursor.execute(sql_insert, (habito_id, fecha))
        
        time.sleep(5) 
        
        sql_update = "UPDATE habitos SET racha_actual = racha_actual + 1 WHERE id = %s"
        cursor.execute(sql_update, (habito_id,))

        conn.commit()
        return jsonify({"mensaje": "Cumplimiento guardado y racha actualizada"}), 201
    finally:
        cursor.close()
        conn.close()

@app.route('/api/habitos/<int:habito_id>/historial', methods=['GET'])
def ver_historial(habito_id):
    conn = get_db_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT fecha, notas FROM cumplimientos WHERE habito_id = %s ORDER BY fecha DESC"
        cursor.execute(sql, (habito_id,))
        return jsonify(cursor.fetchall()), 200
    finally:
        cursor.close()
        conn.close()

@app.route('/api/resumen', methods=['GET'])
def resumen_habitos():
    conn = get_db_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nombre, racha_actual FROM habitos")
        return jsonify(cursor.fetchall()), 200
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)