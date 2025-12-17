"""
Componente para exibição do histórico de chat
"""

import streamlit as st
from src.utils import format_message_html


def render_chat_history():
    """Renderiza o histórico completo de mensagens"""

    chat_container = st.container()

    with chat_container:
        if len(st.session_state.messages) == 0:
            # Mensagem de boas-vindas
            st.info("👋 Olá! Sou seu assistente de IA. Como posso ajudar você hoje?")
        else:
            # Exibe todas as mensagens
            for message in st.session_state.messages:
                role = message["role"]
                content = message["content"]
                timestamp = message.get("timestamp", "")

                st.markdown(
                    format_message_html(role, content, timestamp),
                    unsafe_allow_html=True
                )
