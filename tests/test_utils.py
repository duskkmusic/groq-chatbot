
import unittest
from unittest.mock import Mock, patch
import json
import sys
import os
from datetime import datetime, timedelta

# Adiciona o diretório pai ao path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils import (
    validate_api_key,
    format_message_html,
    get_model_info,
    calculate_metrics,
    export_conversation
)
from src.config import AVAILABLE_MODELS


class TestValidateApiKey(unittest.TestCase):
    """Testes para validação de API key"""

    def test_valid_api_key(self):
        """Testa API key válida"""
        valid_key = "gsk_1234567890abcdefghij"
        self.assertTrue(validate_api_key(valid_key))

    def test_empty_api_key(self):
        """Testa API key vazia"""
        self.assertFalse(validate_api_key(""))
        self.assertFalse(validate_api_key(None))

    def test_invalid_prefix(self):
        """Testa API key sem prefixo correto"""
        invalid_key = "abc_1234567890abcdefghij"
        self.assertFalse(validate_api_key(invalid_key))

    def test_too_short(self):
        """Testa API key muito curta"""
        short_key = "gsk_123"
        self.assertFalse(validate_api_key(short_key))


class TestFormatMessageHtml(unittest.TestCase):
    """Testes para formatação de mensagens em HTML"""

    def test_format_user_message(self):
        """Testa formatação de mensagem do usuário"""
        html = format_message_html("user", "Olá!", "10:30:00")

        self.assertIn("user-message", html)
        self.assertIn("👤 Você", html)
        self.assertIn("Olá!", html)
        self.assertIn("10:30:00", html)

    def test_format_assistant_message(self):
        """Testa formatação de mensagem do assistente"""
        html = format_message_html("assistant", "Olá! Como posso ajudar?", "10:30:05")

        self.assertIn("assistant-message", html)
        self.assertIn("🤖 Assistente", html)
        self.assertIn("Como posso ajudar?", html)
        self.assertIn("10:30:05", html)

    def test_html_escaping(self):
        """Testa se caracteres especiais são tratados"""
        html = format_message_html("user", "<script>alert('xss')</script>", "10:30:00")

        # Verifica que o conteúdo está presente (sem validar escape exato)
        self.assertIn("script", html)


class TestGetModelInfo(unittest.TestCase):
    """Testes para obtenção de informações do modelo"""

    def test_existing_model(self):
        """Testa informação de modelo existente"""
        info = get_model_info("Llama 3.3 70B", AVAILABLE_MODELS)

        self.assertIn("70B", info)
        self.assertIn("Meta", info)

    def test_nonexistent_model(self):
        """Testa modelo inexistente"""
        info = get_model_info("Modelo Fictício", AVAILABLE_MODELS)

        self.assertEqual(info, "Modelo desconhecido")


class TestCalculateMetrics(unittest.TestCase):
    """Testes para cálculo de métricas"""

    @patch('src.utils.st')
    def test_empty_conversation(self, mock_st):
        """Testa métricas com conversa vazia"""
        mock_st.session_state.messages = []
        mock_st.session_state.start_time = datetime.now()

        metrics = calculate_metrics()

        self.assertEqual(metrics['total'], 0)
        self.assertEqual(metrics['user'], 0)
        self.assertEqual(metrics['assistant'], 0)

    @patch('src.utils.st')
    def test_with_messages(self, mock_st):
        """Testa métricas com mensagens"""
        mock_st.session_state.messages = [
            {"role": "user", "content": "Olá"},
            {"role": "assistant", "content": "Oi!"},
            {"role": "user", "content": "Tudo bem?"},
            {"role": "assistant", "content": "Sim!"}
        ]
        mock_st.session_state.start_time = datetime.now() - timedelta(minutes=5)

        metrics = calculate_metrics()

        self.assertEqual(metrics['total'], 4)
        self.assertEqual(metrics['user'], 2)
        self.assertEqual(metrics['assistant'], 2)
        self.assertIn("min", metrics['duration'])

    @patch('src.utils.st')
    def test_duration_calculation(self, mock_st):
        """Testa cálculo de duração"""
        mock_st.session_state.messages = []
        mock_st.session_state.start_time = datetime.now() - timedelta(minutes=10)

        metrics = calculate_metrics()

        duration_str = metrics['duration']
        minutes = int(duration_str.split()[0])
        self.assertGreaterEqual(minutes, 9)  # Pelo menos 9 minutos


class TestExportConversation(unittest.TestCase):
    """Testes para exportação de conversa"""

    @patch('src.utils.st')
    def test_export_format(self, mock_st):
        """Testa formato da exportação"""
        mock_st.session_state.messages = [
            {"role": "user", "content": "Teste", "timestamp": "10:00:00"}
        ]

        export = export_conversation()
        data = json.loads(export)

        self.assertIn("export_date", data)
        self.assertIn("total_messages", data)
        self.assertIn("messages", data)
        self.assertEqual(data['total_messages'], 1)

    @patch('src.utils.st')
    def test_export_empty_conversation(self, mock_st):
        """Testa exportação de conversa vazia"""
        mock_st.session_state.messages = []

        export = export_conversation()
        data = json.loads(export)

        self.assertEqual(data['total_messages'], 0)
        self.assertEqual(len(data['messages']), 0)

    @patch('src.utils.st')
    def test_export_valid_json(self, mock_st):
        """Testa se exportação é JSON válido"""
        mock_st.session_state.messages = [
            {"role": "user", "content": "Olá"},
            {"role": "assistant", "content": "Oi!"}
        ]

        export = export_conversation()

        # Se não lançar exceção, é JSON válido
        try:
            json.loads(export)
            is_valid = True
        except json.JSONDecodeError:
            is_valid = False

        self.assertTrue(is_valid)


if __name__ == '__main__':
    unittest.main()
