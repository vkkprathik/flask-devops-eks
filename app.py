# app.py
from flask import Flask, jsonify, request
import time
import os
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from functools import wraps

app = Flask(__name__)

# --- Prometheus metrics ---
REQUEST_COUNT = Counter(
    'app_request_count_total',
    'Total request count',
    ['method', 'endpoint', 'status']
)

REQUEST_LATENCY = Histogram(
    'app_request_latency_seconds',
    'Request latency in seconds',
    ['endpoint']
)

# --- Routes ---

@app.route('/')
def home():
    start = time.time()
    REQUEST_COUNT.labels(method='GET', endpoint='/', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/').observe(time.time() - start)
    return jsonify({
        "status": "ok",
        "message": "DevOps Portfolio App",
        "version": os.getenv("APP_VERSION", "1.0.0")
    })

@app.route('/health')
def health():
    start = time.time()
    REQUEST_COUNT.labels(method='GET', endpoint='/health', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/health').observe(time.time() - start)
    return jsonify({
        "status": "healthy",
        "uptime": "ok"
    }), 200

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

# --- Run ---
if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)