from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Dockerized Flask App with CI Pipeline!"

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "message": "Application is running successfully"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)