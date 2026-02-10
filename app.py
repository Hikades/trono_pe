import sqlite3
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('tronope.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/banos', methods=['GET'])
def get_banos():
    conn = get_db_connection()
    banos = conn.execute('SELECT * FROM banos').fetchall()
    conn.close()
    return jsonify([dict(row) for row in banos])

@app.route('/api/banos', methods=['POST'])
def add_bano():
    nuevo_bano = request.get_json()
    nombre = nuevo_bano['nombre']
    lat = nuevo_bano['lat']
    lng = nuevo_bano['lng']
    precio = nuevo_bano['precio']

    conn = get_db_connection()
    conn.execute('INSERT INTO banos (nombre, lat, lng, precio) VALUES (?, ?, ?, ?)',
                (nombre, lat, lng, precio))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'}), 201

if __name__ == '__main__':
    app.run(debug=True)