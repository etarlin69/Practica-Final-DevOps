from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hola Mundo! Practica Final DevOps - Estarlin De La Cruz (2023-0971)"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
