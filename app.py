
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My Containerized App</title>
        </head>
        <body>
            <h1>Welcome to My Cloud Project!</h1>
            <h2>Deployed with Docker and AWS</h2>
            <p>Persevex Cloud Computing Project</p>
            <p>Version: V2</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "containerized-app",
        "version": "V1"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
