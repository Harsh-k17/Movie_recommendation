from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def home():
    return "Hello! Mera Python server chal raha hai."


@app.get("/api/status")
def status():
    return jsonify({"status": "ok", "service": "python-server"})


@app.post("/api/echo")
def echo():
    data = request.get_json(silent=True) or {}
    return jsonify({"received": data}), 201


if __name__ == "__main__":
    # debug=True sirf development ke liye use karein
    app.run(host="127.0.0.1", port=5000, debug=True)