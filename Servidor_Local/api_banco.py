# Arquivo: api_banco.py
from flask import Flask, jsonify, request

app = Flask(__name__)

# Banco de dados em memória (Simulação)
# Cada usuário tem ID, Nome e uma lista de 'news' vazia.
banco_de_dados = {
    1: {"id": 1, "name": "Maria", "news": []},
    2: {"id": 2, "name": "João", "news": []},
    3: {"id": 3, "name": "Ana", "news": []}
}

# Rota GET: Retorna os dados do usuário
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = banco_de_dados.get(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404

# Rota PUT: Atualiza os dados do usuário (recebe a nova news)
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = banco_de_dados.get(user_id)
    if user:
        dados_novos = request.json
        # Atualiza a lista de news
        banco_de_dados[user_id] = dados_novos
        print(f"USER {user_id} ATUALIZADO: {dados_novos['news']}")
        return jsonify(dados_novos), 200
    return jsonify({"error": "User not found"}), 404

if __name__ == '__main__':
    print("API do Banco rodando na porta 5000...")
    app.run(port=5000, debug=True)                