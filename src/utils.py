"""
Funções auxiliares do projeto
"""

import streamlit as st
import json
from datetime import datetime
from typing import Dict, List


def initialize_session_state():
    """Inicializa variáveis de sessão do Streamlit"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "total_tokens" not in st.session_state:
        st.session_state.total_tokens = 0
    if "start_time" not in st.session_state:
        st.session_state.start_time = datetime.now()


def clear_conversation():
    """Limpa histórico de conversas"""
    st.session_state.messages = []
    st.session_state.total_tokens = 0
    st.session_state.start_time = datetime.now()


def calculate_metrics() -> Dict[str, any]:
    """
    Calcula métricas da sessão atual

    Returns:
        Dicionário com métricas calculadas
    """
    total_messages = len(st.session_state.messages)
    user_messages = sum(1 for msg in st.session_state.messages if msg["role"] == "user")
    assistant_messages = sum(1 for msg in st.session_state.messages if msg["role"] == "assistant")

    elapsed_time = datetime.now() - st.session_state.start_time
    minutes = int(elapsed_time.total_seconds() / 60)

    return {
        "total": total_messages,
        "user": user_messages,
        "assistant": assistant_messages,
        "duration": f"{minutes} min"
    }


def export_conversation() -> str:
    """
    Exporta conversa em formato JSON

    Returns:
        String JSON da conversa
    """
    conversation_data = {
        "export_date": datetime.now().isoformat(),
        "total_messages": len(st.session_state.messages),
        "messages": st.session_state.messages
    }
    return json.dumps(conversation_data, indent=2, ensure_ascii=False)


def validate_api_key(api_key: str) -> bool:
    """
    Valida formato da API key do Groq

    Args:
        api_key: Chave da API a validar

    Returns:
        True se válida, False caso contrário
    """
    if not api_key:
        return False
    if not api_key.startswith("gsk_"):
        return False
    if len(api_key) < 20:
        return False
    return True


def format_message_html(role: str, content: str, timestamp: str) -> str:
    """
    Formata mensagem em HTML

    Args:
        role: Papel (user ou assistant)
        content: Conteúdo da mensagem
        timestamp: Horário da mensagem

    Returns:
        String HTML formatada
    """
    if role == "user":
        return f"""
        <div class="user-message">
            <small style="color: #666;">👤 Você · {timestamp}</small><br>
            <span style="color: #1a1a1a;">{content}</span>
        </div>
        """
    else:
        return f"""
        <div class="assistant-message">
            <small style="color: #666;">🤖 Assistente · {timestamp}</small><br>
            <span style="color: #1a1a1a;">{content}</span>
        </div>
        """


def get_model_info(model_name: str, models_dict: Dict) -> str:
    """
    Retorna informações sobre um modelo

    Args:
        model_name: Nome do modelo
        models_dict: Dicionário com informações dos modelos

    Returns:
        String com informações formatadas
    """
    if model_name in models_dict:
        info = models_dict[model_name]
        return f"{info['description']} ({info['parameters']} - {info['provider']})"
    return "Modelo desconhecido"
