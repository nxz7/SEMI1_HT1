from flask import Flask, jsonify, Response
from flask_cors import CORS
import json
from collections import OrderedDict

app = Flask(__name__)
CORS(app)

@app.route('/check')
def check():
    print("ok")
    return '', 200

@app.route('/get-data')
def info():
    data = OrderedDict()
    data["Instancia"] = "Maquina 2 - API2"
    data["Curso"] = "Seminario de sistemas 1 A"
    data["Grupo"] = "Grupo3 - HT2"
    
    response_json = json.dumps(data, sort_keys=False, indent=2) 
    return Response(response_json, mimetype='application/json')

if __name__ == '__main__':
    print("API2 >> http://localhost:3000")
    app.run(host='0.0.0.0', port=3000)
