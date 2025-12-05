from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import uuid

app = Flask(__name__)
CORS(app)

# Pasta para salvar arquivos enviados
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Estrutura simples em memória (para começar)
users = {}
messages = []

@app.route("/register", methods=["POST"])
def register():
    username = request.json.get("username")
    if not username:
        return jsonify({"error": "Digite um nome de usuário"}), 400

    if username in users:
        return jsonify({"error": "Usuário já existe"}), 400

    users[username] = True
    return jsonify({"success": True})

@app.route("/send_message", methods=["POST"])
def send_message():
    username = request.json.get("username")
    text = request.json.get("text")
    if not username or not text:
        return jsonify({"error": "Dados faltando"}), 400

    messages.append({"username": username, "text": text})
    return jsonify({"success": True})

@app.route("/send_file", methods=["POST"])
def send_file():
    username = request.form.get("username")
    file = request.files.get("file")
    if not username or not file:
        return jsonify({"error": "Dados faltando"}), 400

    filename = f"{uuid.uuid4().hex}_{file.filename}"
    file.save(os.path.join(UPLOAD_FOLDER, filename))
    messages.append({"username": username, "file": filename})
    return jsonify({"success": True, "filename": filename})

@app.route("/get_messages", methods=["GET"])
def get_messages():
    return jsonify(messages)

@app.route("/uploads/<filename>")
def get_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
