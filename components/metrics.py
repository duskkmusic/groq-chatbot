"""
Componente para exibição de métricas
"""

import streamlit as st
from src.utils import calculate_metrics


def render_metrics():
    """Renderiza métricas em cards"""

    if len(st.session_state.messages) > 0:
        metrics = calculate_metrics()

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="📊 Total de Mensagens",
                value=metrics["total"]
            )

        with col2:
            st.metric(
                label="👤 Suas Mensagens",
                value=metrics["user"]
            )

        with col3:
            st.metric(
                label="🤖 Respostas IA",
                value=metrics["assistant"]
            )

        with col4:
            st.metric(
                label="⏱️ Duração",
                value=metrics["duration"]
            )


def render_metrics_detailed():
    """Renderiza métricas detalhadas"""

    if len(st.session_state.messages) > 0:
        metrics = calculate_metrics()

        st.subheader("📈 Estatísticas Detalhadas")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Interações:**")
            st.write(f"- Mensagens enviadas: {metrics['user']}")
            st.write(f"- Respostas recebidas: {metrics['assistant']}")
            st.write(f"- Total: {metrics['total']}")

        with col2:
            st.markdown("**Tempo:**")
            st.write(f"- Duração da sessão: {metrics['duration']}")

            # Calcula média de mensagens por minuto
            duration_minutes = int(metrics['duration'].split()[0])
            if duration_minutes > 0:
                avg_msgs = metrics['total'] / duration_minutes
                st.write(f"- Média: {avg_msgs:.1f} msgs/min")
