"""
Classe principal do Chatbot com Groq AI
"""

from groq import Groq
import streamlit as st
from datetime import datetime
from typing import Optional, Generator


class GroqChatbot:
    """Gerencia interações com a API Groq"""

    MODELS = {
        "Llama 3.3 70B": "llama-3.3-70b-versatile",
        "Llama 3.1 8B": "llama-3.1-8b-instant",
        "Mixtral 8x7B": "mixtral-8x7b-32768",
        "Gemma 2 9B": "gemma2-9b-it"
    }

    def __init__(self, api_key: str):
        """
        Inicializa o cliente Groq

        Args:
            api_key: Chave da API Groq
        """
        try:
            self.client = Groq(api_key=api_key)
        except Exception as e:
            st.error(f"❌ Erro ao inicializar cliente Groq: {str(e)}")
            self.client = None

    def chat(
        self,
        user_message: str,
        model: str,
        temperature: float,
        max_tokens: int,
        stream: bool = True
    ) -> Optional[str | Generator]:
        """
        Envia mensagem para o modelo e retorna resposta

        Args:
            user_message: Mensagem do usuário
            model: ID do modelo a usar
            temperature: Controla aleatoriedade (0.0-2.0)
            max_tokens: Comprimento máximo da resposta
            stream: Se True, retorna generator para streaming

        Returns:
            Resposta do modelo ou generator de chunks
        """
        if self.client is None:
            return "❌ Cliente Groq não inicializado. Verifique sua API key."

        # Adiciona mensagem do usuário ao histórico
        st.session_state.messages.append({
            "role": "user",
            "content": user_message,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        })

        try:
            # Prepara mensagens para a API (apenas role e content)
            messages_for_api = [
                {"role": msg["role"], "content": msg["content"]}
                for msg in st.session_state.messages
                if msg["role"] in ["user", "assistant"]
            ]

            # Chama API Groq
            if stream:
                response = self.client.chat.completions.create(
                    model=model,
                    messages=messages_for_api,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    stream=True
                )
                return response
            else:
                response = self.client.chat.completions.create(
                    model=model,
                    messages=messages_for_api,
                    temperature=temperature,
                    max_tokens=max_tokens,
                )
                return response.choices[0].message.content

        except Exception as e:
            error_msg = f"❌ Erro na API Groq: {str(e)}"
            st.error(error_msg)
            return error_msg

    @staticmethod
    def add_assistant_message(content: str, timestamp: str):
        """
        Adiciona mensagem do assistente ao histórico

        Args:
            content: Conteúdo da mensagem
            timestamp: Horário da mensagem
        """
        st.session_state.messages.append({
            "role": "assistant",
            "content": content,
            "timestamp": timestamp
        })
