from flask import Flask, request, jsonify
import sys

app = Flask(__name__)
store = {}

@app.route('/put', methods=['POST'])
def put():
    data = request.json
    store[data['key']] = data['value']
    return jsonify({"status": "stored"})

@app.route('/get/<key>')
def get(key):
    if key in store:
        return jsonify({"value": store[key]})
    return jsonify({"error": "not found"}), 404

@app.route('/health')
def health():
    return jsonify({"status": "alive"})

@app.route('/all')
def all_data():
    return jsonify(store)

if __name__ == "__main__":
    port = int(sys.argv[1])
    app.run(port=port)