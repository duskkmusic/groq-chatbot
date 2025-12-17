"""
Testes unitários para a classe GroqChatbot
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# Adiciona o diretório pai ao path para importar módulos
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.chatbot import GroqChatbot


class TestGroqChatbot(unittest.TestCase):
    """Testes para a classe GroqChatbot"""

    def setUp(self):
        """Configuração antes de cada teste"""
        self.api_key = "gsk_test_key_123456789"

    @patch('src.chatbot.Groq')
    def test_init_success(self, mock_groq):
        """Testa inicialização bem-sucedida do chatbot"""
        mock_client = Mock()
        mock_groq.return_value = mock_client

        chatbot = GroqChatbot(self.api_key)

        self.assertIsNotNone(chatbot.client)
        mock_groq.assert_called_once_with(api_key=self.api_key)

    @patch('src.chatbot.Groq')
    @patch('src.chatbot.st')
    def test_init_failure(self, mock_st, mock_groq):
        """Testa inicialização com erro"""
        mock_groq.side_effect = Exception("API key inválida")

        chatbot = GroqChatbot(self.api_key)

        self.assertIsNone(chatbot.client)
        mock_st.error.assert_called_once()

    def test_models_dict(self):
        """Testa se o dicionário de modelos está correto"""
        expected_models = {
            "Llama 3.3 70B": "llama-3.3-70b-versatile",
            "Llama 3.1 8B": "llama-3.1-8b-instant",
            "Mixtral 8x7B": "mixtral-8x7b-32768",
            "Gemma 2 9B": "gemma2-9b-it"
        }

        self.assertEqual(GroqChatbot.MODELS, expected_models)

    @patch('src.chatbot.Groq')
    @patch('src.chatbot.st')
    def test_chat_without_client(self, mock_st, mock_groq):
        """Testa chat quando cliente não está inicializado"""
        mock_groq.side_effect = Exception("Erro")

        # Simula session_state
        mock_st.session_state.messages = []

        chatbot = GroqChatbot(self.api_key)
        response = chatbot.chat("Olá", "llama-3.3-70b-versatile", 0.7, 1024)

        self.assertIn("não inicializado", response)

    @patch('src.chatbot.Groq')
    @patch('src.chatbot.st')
    def test_chat_with_streaming(self, mock_st, mock_groq):
        """Testa chat com streaming ativado"""
        # Mock do cliente
        mock_client = Mock()
        mock_groq.return_value = mock_client

        # Mock da resposta
        mock_response = Mock()
        mock_client.chat.completions.create.return_value = mock_response

        # Simula session_state
        mock_st.session_state.messages = []

        chatbot = GroqChatbot(self.api_key)
        response = chatbot.chat("Teste", "llama-3.3-70b-versatile", 0.7, 1024, stream=True)

        # Verifica se create foi chamado com os parâmetros corretos
        mock_client.chat.completions.create.assert_called_once()
        call_kwargs = mock_client.chat.completions.create.call_args[1]
        self.assertEqual(call_kwargs['model'], "llama-3.3-70b-versatile")
        self.assertEqual(call_kwargs['temperature'], 0.7)
        self.assertEqual(call_kwargs['max_tokens'], 1024)
        self.assertTrue(call_kwargs['stream'])

    @patch('src.chatbot.Groq')
    @patch('src.chatbot.st')
    def test_chat_without_streaming(self, mock_st, mock_groq):
        """Testa chat sem streaming"""
        # Mock do cliente
        mock_client = Mock()
        mock_groq.return_value = mock_client

        # Mock da resposta
        mock_choice = Mock()
        mock_choice.message.content = "Resposta de teste"
        mock_response = Mock()
        mock_response.choices = [mock_choice]
        mock_client.chat.completions.create.return_value = mock_response

        # Simula session_state
        mock_st.session_state.messages = []

        chatbot = GroqChatbot(self.api_key)
        response = chatbot.chat("Teste", "llama-3.3-70b-versatile", 0.7, 1024, stream=False)

        self.assertEqual(response, "Resposta de teste")

    @patch('src.chatbot.st')
    def test_add_assistant_message(self, mock_st):
        """Testa adição de mensagem do assistente"""
        mock_st.session_state.messages = []

        GroqChatbot.add_assistant_message("Teste", "10:30:45")

        self.assertEqual(len(mock_st.session_state.messages), 1)
        self.assertEqual(mock_st.session_state.messages[0]['role'], 'assistant')
        self.assertEqual(mock_st.session_state.messages[0]['content'], 'Teste')
        self.assertEqual(mock_st.session_state.messages[0]['timestamp'], '10:30:45')


class TestChatbotIntegration(unittest.TestCase):
    """Testes de integração (requerem API key válida)"""

    @unittest.skip("Requer API key válida e conexão com internet")
    def test_real_api_call(self):
        """Teste de chamada real à API (desativado por padrão)"""
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            self.skipTest("GROQ_API_KEY não configurada")

        chatbot = GroqChatbot(api_key)
        response = chatbot.chat("Olá", "llama-3.1-8b-instant", 0.7, 100, stream=False)

        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)


if __name__ == '__main__':
    unittest.main()
