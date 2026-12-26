from flask import Flask, jsonify
from datetime import datetime, timezone
import os
import socket

app = Flask(__name__)

@app.get("/")
def home():
    return """
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>DevOps Week 1 - Sample App</title>
        <style>
          body { font-family: system-ui, sans-serif; margin: 3rem auto; max-width: 760px;
                 padding: 0 1rem; background: #f5f7fb; color: #172033; }
          main { background: white; padding: 2rem; border-radius: 14px;
                 box-shadow: 0 8px 28px #17203312; }
          code { background: #eef2ff; padding: .2rem .4rem; border-radius: 5px; }
        </style>
      </head>
      <body>
        <main>
          <h1>It works! Well 🚀</h1>
          <p>Your Nginx web server is forwarding requests to the application server. This is Laptop VM</p>
          <p>Project: <strong>Production-Ready Web Hosting Infrastructure</strong></p>
          <p>Try the health endpoint: <code>/health</code></p>
          <p>Try the status endpoint: <code>/api/status</code></p>
        </main>
      </body>
    </html>
    """

@app.get("/health")
def health():
    return jsonify(status="healthy"), 200

@app.get("/api/status")
def status():
    return jsonify(
        application="devops-week1-sample",
        status="running",
        hostname=socket.gethostname(),
        timestamp=datetime.now(timezone.utc).isoformat()
    ), 200

if __name__ == "__main__":
    # Local development only. Use Gunicorn for the deployment described in README.
    app.run(host="127.0.0.1", port=8000, debug=False)
