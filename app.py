from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Cloud Computing Project: Python app running on Docker & Kubernetes"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)