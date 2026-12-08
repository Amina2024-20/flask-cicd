from flask import Flask, jsonify

app = Flask(__name__)


def somme(a, b):
    return a + b


@app.get("/")
def home():
    return jsonify(message="Bonjour depuis le pipeline CI/CD Jenkins et Docker", version="1.0")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/add/<int:a>/<int:b>")
def add(a, b):
    return jsonify(a=a, b=b, result=somme(a, b))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)