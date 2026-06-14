from flask import Flask, request, jsonify, send_from_directory
from chatterbot import ChatBot
import os

NOME_ROBO = "CineBot"

app = Flask(__name__, static_folder="static")

robo = ChatBot(
    NOME_ROBO,
    storage_adapter="chatterbot.storage.SQLStorageAdapter",
    database_uri="sqlite:///cinebot.sqlite3",
    read_only=True
)

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/perguntar", methods=["POST"])
def perguntar():
    dados = request.get_json()
    mensagem = dados.get("mensagem", "")

    if not mensagem:
        return jsonify({"resposta": "Por favor, envie uma mensagem."})

    resposta = str(robo.get_response(mensagem))
    return jsonify({"resposta": resposta})

if __name__ == "__main__":
    app.run(debug=True, port=5000)