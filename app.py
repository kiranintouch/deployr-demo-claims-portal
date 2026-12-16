import os
from flask import Flask, jsonify
import PIL

app = Flask(__name__)
VERSION = os.environ.get("APP_VERSION", "2")

@app.get("/")
def index():
    return f"<h1>Claims Portal</h1><p>Release {VERSION}. Pillow {PIL.__version__}</p>"

@app.get("/healthz")
def healthz():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=8080)  # gunicorn serves in the container
