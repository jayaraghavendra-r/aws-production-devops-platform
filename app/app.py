
from flask import Flask, jsonify, render_template
from datetime import datetime, timezone
import os

app = Flask(__name__)

APP_NAME = "AWS Production DevOps Platform"
APP_VERSION = "1.0.0"
ENVIRONMENT = os.getenv("APP_ENV", "development")


@app.route("/")
def home():
    return render_template(
        "index.html",
        app_name=APP_NAME,
        app_version=APP_VERSION,
        environment=ENVIRONMENT
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": APP_NAME,
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200


@app.route("/api/info")
def info():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION,
        "environment": ENVIRONMENT
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
