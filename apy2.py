from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/check')
def check():
    return '', 200

@app.route('/info')
def info():
    return jsonify({
        "Instancia": "Maquina 2 - API2",
        "Curso": "Seminario de sistemas 1 A",
        "Grupo": "Grupo3"
    })

if __name__ == '__main__':
    print("API2 >> http://localhost:3000")
    app.run(host='0.0.0.0', port=3000)
