import os
from flask import Flask

app = Flask(__name__)


@app.route("/")
def welcome():
    return "<h1>Welcome! Your Flask app is live on Render.</h1>"


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
