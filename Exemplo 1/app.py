from flask import Flask, jsonify

app = Flask(__name__)

# Lista de frutas
lista_de_frutas = [
    "Maça",
    "Morango",
    "Banana",
    "Pera",
    "Mango"
]

# Links
@app.route("/")
def home():
    return "Minha primeira API! Acesse: /frutas"

@app.route("/frutas")
def listar_frutas():
    return jsonify(lista_de_frutas)

if __name__ == "__main__":
    app.run(debug=True)