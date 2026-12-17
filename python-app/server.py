import socket
import time
from primes import count_primes_for
from flask import Flask, jsonify, request

VERSION = "2.0"
MESSAGE = "Giga Python flask server!"
PORT = 5000
DEFAULT_SECONDS = 1.0
MAX_SECONDS = 15.0

def requested_seconds():
    seconds = request.args.get("seconds", DEFAULT_SECONDS, type=float)
    return min(max(seconds, 0.0), MAX_SECONDS)

def create_app():
    app = Flask(__name__)
    hostname = socket.gethostname()

    @app.get("/api/message")
    def message():
        return jsonify(message=MESSAGE, application="Kubernetes homework")

    @app.get("/api/info")
    def info():
        return jsonify(hostname=hostname, version=VERSION)

    @app.get("/api/compute")
    def compute():
        started = time.monotonic()
        primes = count_primes_for(requested_seconds())
        return jsonify(
            hostname=hostname,
            execution_time=round(time.monotonic() - started, 2),
            calculation="prime numbers",
            result=primes,
        )

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    return app

def run():
    create_app().run(host="0.0.0.0", port=PORT, threaded=True)
