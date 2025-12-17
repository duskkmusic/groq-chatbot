"""
Componente da barra lateral (sidebar)
"""

import streamlit as st
from datetime import datetime
from src.config import *
from src.utils import calculate_metrics, export_conversation, clear_conversation


def render_sidebar() -> dict:
    """
    Renderiza a sidebar completa

    Returns:
        Dicionário com configurações selecionadas
    """
    config = {}

    with st.sidebar:
        st.header("⚙️ Configurações")

        # API Key
        config["api_key"] = st.text_input(
            "Groq API Key",
            type="password",
            help=f"Obtenha sua chave gratuita em: {GROQ_CONSOLE_URL}",
            placeholder="gsk_..."
        )

        st.divider()

        # Seleção de modelo
        st.subheader("🎯 Modelo de IA")
        config["model_name"] = st.selectbox(
            "Escolha o modelo",
            options=list(AVAILABLE_MODELS.keys()),
            help="Diferentes modelos têm diferentes capacidades e velocidades"
        )
        config["model_id"] = AVAILABLE_MODELS[config["model_name"]]["id"]

        # Mostra info do modelo
        with st.expander("ℹ️ Sobre este modelo"):
            model_info = AVAILABLE_MODELS[config["model_name"]]
            st.write(f"**Descrição:** {model_info['description']}")
            st.write(f"**Parâmetros:** {model_info['parameters']}")
            st.write(f"**Desenvolvedor:** {model_info['provider']}")

        st.divider()

        # Parâmetros avançados
        st.subheader("🔧 Parâmetros")

        config["temperature"] = st.slider(
            "Temperatura",
            min_value=MIN_TEMPERATURE,
            max_value=MAX_TEMPERATURE,
            value=DEFAULT_TEMPERATURE,
            step=0.1,
            help="Controla a criatividade: 0 = mais focado, 2 = mais criativo"
        )

        config["max_tokens"] = st.slider(
            "Tokens Máximos",
            min_value=MIN_TOKENS,
            max_value=MAX_TOKENS,
            value=DEFAULT_MAX_TOKENS,
            step=TOKEN_STEP,
            help="Comprimento máximo da resposta"
        )

        config["enable_streaming"] = st.checkbox(
            "Streaming em tempo real",
            value=True,
            help="Exibe a resposta conforme é gerada"
        )

        st.divider()

        # Métricas
        render_metrics_sidebar()

        st.divider()

        # Ações
        render_actions_sidebar()

        st.divider()

        # Informações do projeto
        render_project_info()

    return config


def render_metrics_sidebar():
    """Renderiza seção de métricas na sidebar"""
    st.subheader("📊 Métricas")

    if len(st.session_state.messages) > 0:
        metrics = calculate_metrics()

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Mensagens", metrics["total"])
            st.metric("Suas msgs", metrics["user"])
        with col2:
            st.metric("Respostas IA", metrics["assistant"])
            st.metric("Duração", metrics["duration"])
    else:
        st.info("Nenhuma conversa iniciada ainda")


def render_actions_sidebar():
    """Renderiza seção de ações na sidebar"""
    st.subheader("🎬 Ações")

    if st.button("🗑️ Limpar Conversa", use_container_width=True):
        clear_conversation()
        st.rerun()

    if len(st.session_state.messages) > 0:
        conversation_json = export_conversation()
        st.download_button(
            label="💾 Exportar Conversa",
            data=conversation_json,
            file_name=f"conversa_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )


def render_project_info():
    """Renderiza informações do projeto"""
    with st.expander("ℹ️ Sobre o Projeto"):
        st.markdown(f"""
        **Versão:** {VERSION}

        **Tecnologias utilizadas:**
        - Python 3.10+
        - Groq API (LLMs gratuitos)
        - Streamlit (Interface web)
        - JSON (Exportação de dados)

        **Modelos disponíveis:**
        - Llama 3.3 70B (Meta)
        - Mixtral 8x7B (Mistral AI)
        - Gemma 2 9B (Google)

        **Funcionalidades:**
        - Streaming em tempo real
        - Múltiplos modelos de IA
        - Histórico de conversas
        - Exportação em JSON
        - Métricas de uso

        ---

        **Links:**
        - [GitHub]({GITHUB_URL})
        - [LinkedIn]({LINKEDIN_URL})
        - [API Groq]({GROQ_CONSOLE_URL})
        """)
