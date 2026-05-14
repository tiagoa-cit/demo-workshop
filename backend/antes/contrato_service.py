# ============================================================
# ❌ CÓDIGO COM PROBLEMAS — backend/antes/contrato_service.py
# LAB 1: Aplique .github/copilot-instructions.md para corrigir
# ============================================================
# Problemas neste arquivo:
#  - Sem type hints
#  - Nomes inconsistentes (inglês/português misturado)
#  - Sem docstrings
#  - Regras de negócio violadas (não valida vigência mínima)
#  - Sem tratamento de erros
#  - Dados sensíveis expostos em print()
#  - Lógica de banco acoplada ao service
# ============================================================

import psycopg2
import json

DB_URL = "postgresql://admin:senha123@localhost/contratos"  # ❌ hardcoded

def get_db():
    return psycopg2.connect(DB_URL)

def createContract(client_id, valor, start_date, end_date, aprovadores):  # ❌ inglês, sem tipos
    conn = get_db()
    cur = conn.cursor()

    # verifica cliente
    cur.execute("SELECT * FROM clientes WHERE id = " + str(client_id))  # ❌ SQL injection
    cliente = cur.fetchone()

    if not cliente:
        print(f"Cliente {client_id} não encontrado")  # ❌ pode vazar PII via ID
        return None

    # calcula dias
    dias = (end_date - start_date).days
    # sem validação de mínimo 30 dias ❌

    # salva no banco
    cur.execute(
        "INSERT INTO contratos (cliente_id, valor, data_inicio, data_fim) VALUES ("
        + str(client_id) + ", " + str(valor) + ", '" + str(start_date) + "', '" + str(end_date) + "')"  # ❌ injection
    )
    conn.commit()
    new_id = cur.lastrowid

    print(f"Contrato criado para cliente {cliente[1]} cpf {cliente[3]}")  # ❌ PII no log

    return {"id": new_id, "status": "ok"}

def getContracts(user_id):  # ❌ sem autorização, retorna tudo
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM contratos")  # ❌ retorna todos os contratos de todos os usuários
    rows = cur.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "cliente": r[1],
            "valor": r[2],
            "cpf_cliente": r[5],  # ❌ expõe PII
            "email": r[6]         # ❌ expõe PII
        })
    return result

def approve(contrato_id, user_id):
    conn = get_db()
    cur = conn.cursor()
    # sem verificar se user tem permissão ❌
    # sem verificar conflito de interesse ❌
    cur.execute("UPDATE contratos SET status = 'aprovado' WHERE id = " + str(contrato_id))  # ❌ injection
    conn.commit()
    return True

def cancelarFatura(fatura_id):
    conn = get_db()
    cur = conn.cursor()
    # sem verificar se já foi cancelada ❌
    cur.execute("UPDATE faturas SET status = 'cancelada' WHERE id = " + str(fatura_id))  # ❌ injection
    conn.commit()
    # permite reabrir fatura cancelada ❌
    cur.execute("UPDATE faturas SET status = 'ativa' WHERE id = " + str(fatura_id))
    conn.commit()
