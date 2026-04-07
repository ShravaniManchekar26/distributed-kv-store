from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from hashing import Hashing
from replication import replicate
from hashing import Hashing

app = Flask(__name__)
CORS(app)

nodes = [
    "http://127.0.0.1:5001",
    "http://127.0.0.1:5002",
    "http://127.0.0.1:5003"
]

hash_ring = Hashing(nodes)

@app.route('/')
def home():
    return "Distributed KV Store Manager Running"

# PUT with replication
@app.route('/put', methods=['POST'])
def put():
    data = request.json
    key = data['key']
    value = data['value']

    replica_nodes = hash_ring.get_replica_nodes(key)

    result = replicate(replica_nodes, key, value)

    return jsonify({
        "replicas": replica_nodes,
        "result": result
    })

# GET with fallback
@app.route('/get/<key>')
def get(key):
    replica_nodes = hash_ring.get_replica_nodes(key)

    for node in replica_nodes:
        try:
            res = requests.get(f"{node}/get/{key}")
            if res.status_code == 200:
                return jsonify({
                    "node": node,
                    "value": res.json()
                })
        except:
            continue

    return jsonify({"error": "Key not found in any node"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5000)