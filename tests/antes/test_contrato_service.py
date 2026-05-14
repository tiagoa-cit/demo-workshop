# ============================================================
# ❌ TESTES COM PROBLEMAS — tests/antes/test_contrato_service.py
# LAB 2: Aplique .github/instructions/tests.instructions.md
# ============================================================
# Problemas neste arquivo:
#  - Sem estrutura describe/it (classes/métodos descritivos)
#  - Dados hardcoded em vez de factories
#  - Testa implementação interna, não comportamento
#  - Sem padrão AAA (Arrange/Act/Assert)
#  - Sem fixtures — cria conexão de banco real em cada teste
#  - Nomes de teste genéricos e pouco descritivos
#  - Sem cobertura de casos de erro
# ============================================================

import unittest
from datetime import date
from unittest.mock import MagicMock, patch

# Importa direto o módulo "antes" para demo
import sys
sys.path.insert(0, '.')
from backend.antes.contrato_service import createContract, getContracts, approve


class TestContrato(unittest.TestCase):

    def test1(self):
        # ❌ nome genérico — o que este teste verifica?
        mock_conn = MagicMock()
        mock_cur = MagicMock()
        mock_conn.cursor.return_value = mock_cur
        mock_cur.fetchone.return_value = (1, "Empresa X", 50000)

        with patch('backend.antes.contrato_service.get_db', return_value=mock_conn):
            result = createContract(
                1,          # ❌ hardcoded sem contexto
                50000,      # ❌ o que é esse valor?
                date(2024, 1, 1),
                date(2024, 12, 31),
                []
            )

        # ❌ verifica se o método foi chamado (testa implementação, não comportamento)
        mock_cur.execute.assert_called()  # não verifica O QUÊ foi executado
        self.assertIsNotNone(result)

    def test2(self):
        # ❌ sem mock — tenta conectar em banco real
        # ❌ vai falhar em qualquer ambiente de CI
        try:
            result = getContracts(1)
            self.assertIsInstance(result, list)
        except Exception:
            pass  # ❌ silencia erros — teste sempre passa mesmo quando falha

    def test_approve(self):
        # ❌ sem verificar regras de negócio (conflito de interesse, nível de aprovação)
        mock_conn = MagicMock()
        mock_cur = MagicMock()
        mock_conn.cursor.return_value = mock_cur

        with patch('backend.antes.contrato_service.get_db', return_value=mock_conn):
            result = approve(1, 1)  # ❌ mesmo ID de contrato e aprovador — conflito!

        self.assertTrue(result)  # ❌ passou mesmo com conflito de interesse

    def test_criar_sem_cliente(self):
        # ❌ faz mock do cursor mas não verifica o comportamento esperado
        mock_conn = MagicMock()
        mock_cur = MagicMock()
        mock_cur.fetchone.return_value = None  # simula cliente não encontrado
        mock_conn.cursor.return_value = mock_cur

        with patch('backend.antes.contrato_service.get_db', return_value=mock_conn):
            result = createContract(999, 1000, date.today(), date.today(), [])

        self.assertIsNone(result)
        # ❌ não verifica se a mensagem de erro correta foi gerada
        # ❌ não verifica se PII foi logado (o bug do print com cpf)
        # ❌ não verifica que vigência mínima foi respeitada (1 dia < 30 dias)


if __name__ == '__main__':
    unittest.main()
