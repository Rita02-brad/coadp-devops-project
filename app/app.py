

from flask import Flask, jsonify, Response, request
import socket
import os
import redis

from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Redis connection
cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)

# Prometheus request counter
REQUEST_COUNT = Counter(
    "coadp_http_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"]
)

@app.after_request
def record_request(response):
    if request.endpoint != "metrics":
        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=request.endpoint or "unknown",
            status=response.status_code
        ).inc()
    return response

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

@app.route("/cache")
def cache_demo():
    try:
        cached_message = cache.get("coadp:message")

        if cached_message:
            return jsonify({
                "message": cached_message,
                "cache_status": "HIT"
            })

        message = "Hello from COADP Redis cache!"
        cache.set("coadp:message", message, ex=60)

        return jsonify({
            "message": message,
            "cache_status": "MISS"
        })

    except redis.RedisError as error:
        return jsonify({
            "error": "Redis connection failed",
            "details": str(error)
        }), 503

@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000))
    )
