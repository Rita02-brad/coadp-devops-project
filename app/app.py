from flask import Flask, jsonify
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Container Orchestration Platform is running!",
        "application": "COADP",
        "instance": socket.gethostname()
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "instance": socket.gethostname()
    }), 200

@app.route("/info")
def info():
    return jsonify({
        "application": "COADP",
        "hostname": socket.gethostname(),
        "environment": os.getenv("APP_ENV", "development")
    })

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000))
    )
