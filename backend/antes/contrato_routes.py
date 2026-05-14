# ============================================================
# ❌ CÓDIGO COM PROBLEMAS — backend/antes/contrato_routes.py
# LAB 6: Use @security-reviewer para identificar as falhas
# ============================================================
# Problemas de segurança neste arquivo (para o agente encontrar):
#  - Sem autenticação em endpoints sensíveis
#  - SQL Injection em múltiplos endpoints
#  - PII exposto em logs e respostas de erro
#  - Credenciais hardcoded
#  - CORS totalmente aberto
#  - Sem rate limiting
#  - Dados sensíveis retornados sem mascaramento
#  - IDOR: qualquer usuário acessa qualquer contrato
# ============================================================

from flask import Flask, request, jsonify
import psycopg2
import logging

app = Flask(__name__)

# ❌ CORS totalmente aberto
@app.after_request
def add_cors(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = '*'
    return response

# ❌ Credenciais hardcoded
DB_CONFIG = {
    "host": "localhost",
    "database": "contratos",
    "user": "admin",
    "password": "Admin@123!",  # ❌ senha em texto no código
}

API_KEY = "sk-prod-abc123xyz789secret"  # ❌ chave de API hardcoded

def get_db():
    return psycopg2.connect(**DB_CONFIG)

# ❌ Sem autenticação — qualquer pessoa acessa
@app.route('/contratos/<contrato_id>', methods=['GET'])
def get_contrato(contrato_id):
    conn = get_db()
    cur = conn.cursor()

    # ❌ SQL Injection — contrato_id não é validado
    query = f"SELECT * FROM contratos WHERE id = {contrato_id}"
    cur.execute(query)
    contrato = cur.fetchone()

    if not contrato:
        # ❌ Expõe detalhes internos do banco
        logging.error(f"Contrato {contrato_id} não encontrado na tabela contratos do schema public")
        return jsonify({"error": f"Registro {contrato_id} ausente em contratos"}), 404

    # ❌ Retorna CPF, email e dados bancários sem mascaramento
    return jsonify({
        "id": contrato[0],
        "cliente_nome": contrato[1],
        "cliente_cpf": contrato[5],        # ❌ PII exposto
        "cliente_email": contrato[6],      # ❌ PII exposto
        "dados_bancarios": contrato[7],    # ❌ dado sensível exposto
        "valor": contrato[2],
    })

# ❌ Sem autenticação, sem validação de permissão
@app.route('/contratos', methods=['POST'])
def criar_contrato():
    data = request.json
    conn = get_db()
    cur = conn.cursor()

    nome_cliente = data.get('nome_cliente', '')
    valor = data.get('valor', 0)

    # ❌ SQL Injection via concatenação
    query = (
        "INSERT INTO contratos (cliente_nome, valor) VALUES ('"
        + nome_cliente + "', " + str(valor) + ")"
    )
    cur.execute(query)
    conn.commit()

    # ❌ Log com PII
    logging.info(f"Contrato criado: cliente={nome_cliente}, CPF={data.get('cpf')}, email={data.get('email')}")

    return jsonify({"status": "criado"}), 201

# ❌ IDOR — qualquer usuário pode aprovar qualquer contrato
@app.route('/contratos/<contrato_id>/aprovar', methods=['POST'])
def aprovar_contrato(contrato_id):
    # ❌ Sem verificar quem está logado
    # ❌ Sem verificar se tem permissão para este contrato específico
    # ❌ Sem verificar conflito de interesse
    conn = get_db()
    cur = conn.cursor()
    cur.execute(f"UPDATE contratos SET status = 'aprovado' WHERE id = {contrato_id}")  # ❌ injection
    conn.commit()
    return jsonify({"status": "aprovado"})

# ❌ Debug mode ativo — nunca em produção
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)  # ❌ debug=True + host 0.0.0.0
