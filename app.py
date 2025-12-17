import streamlit as st
from datetime import datetime

# Imports do projeto
from src.chatbot import GroqChatbot
from src.config import *
from src.utils import (
    initialize_session_state,
    clear_conversation,
    calculate_metrics,
    export_conversation,
    validate_api_key,
    format_message_html
)
from components.sidebar import render_sidebar
from components.chat_display import render_chat_history
from components.metrics import render_metrics


def main():
    """Função principal da aplicação"""

    # Configuração da página
    st.set_page_config(**PAGE_CONFIG)

    # CSS customizado
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    # Inicializa session state
    initialize_session_state()

    # Cabeçalho
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title(f"🤖 {PROJECT_NAME}")
        st.markdown(f"*{PROJECT_DESCRIPTION}*")

    # Renderiza sidebar e obtém configurações
    sidebar_config = render_sidebar()

    # Valida API key
    if not sidebar_config["api_key"]:
        st.warning("⚠️ Insira sua API key do Groq na barra lateral para começar")
        st.info(f"🔑 Obtenha uma chave gratuita em: {GROQ_CONSOLE_URL}")
        st.stop()

    if not validate_api_key(sidebar_config["api_key"]):
        st.error("❌ API key inválida! Deve começar com 'gsk_' e ter pelo menos 20 caracteres")
        st.stop()

    # Inicializa chatbot
    try:
        chatbot = GroqChatbot(sidebar_config["api_key"])
        if chatbot.client is None:
            st.error("❌ Não foi possível inicializar o chatbot. Verifique sua API key.")
            st.stop()
    except Exception as e:
        st.error(f"❌ Erro ao criar chatbot: {str(e)}")
        st.info("💡 Dica: Verifique se sua API key está correta e se você tem conexão com a internet.")
        st.stop()

    # Renderiza histórico de mensagens
    render_chat_history()

    # Input do usuário
    user_input = st.chat_input("Digite sua mensagem aqui...")

    if user_input:
        # Gera resposta
        with st.spinner(f"🤔 {sidebar_config['model_name']} está pensando..."):
            if sidebar_config["enable_streaming"]:
                # Modo streaming
                response_stream = chatbot.chat(
                    user_input,
                    sidebar_config["model_id"],
                    sidebar_config["temperature"],
                    sidebar_config["max_tokens"],
                    stream=True
                )

                # Container para resposta
                response_container = st.container()

                with response_container:
                    # Mostra mensagem do usuário
                    st.markdown(
                        format_message_html("user", user_input, datetime.now().strftime('%H:%M:%S')),
                        unsafe_allow_html=True
                    )

                    # Streaming da resposta
                    response_placeholder = st.empty()
                    full_response = ""
                    timestamp = datetime.now().strftime('%H:%M:%S')

                    for chunk in response_stream:
                        if chunk.choices[0].delta.content:
                            full_response += chunk.choices[0].delta.content
                            response_placeholder.markdown(
                                format_message_html("assistant", full_response, timestamp),
                                unsafe_allow_html=True
                            )

                # Adiciona ao histórico
                chatbot.add_assistant_message(full_response, timestamp)

            else:
                # Modo sem streaming
                response = chatbot.chat(
                    user_input,
                    sidebar_config["model_id"],
                    sidebar_config["temperature"],
                    sidebar_config["max_tokens"],
                    stream=False
                )

                chatbot.add_assistant_message(
                    response,
                    datetime.now().strftime("%H:%M:%S")
                )

        st.rerun()


if __name__ == "__main__":
    main()
