# 🤖 Chatbot Profissional com Groq AI

<p align="center">
  <img src="assets/screenshots/chat-active.png" width="900"/>
</p>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-red.svg)
![Groq](https://img.shields.io/badge/Groq-API-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Code Style](https://img.shields.io/badge/Code%20Style-Black-black.svg)

**Chatbot inteligente construído com Python, Streamlit e modelos de IA da Groq**

[Demonstração](#-demonstração) • [Instalação](#-instalação-rápida) • [Uso](#-uso) • [Deploy](#-deploy)

</div>

---

## 🎯 Sobre o Projeto

Este projeto é um **chatbot interativo** desenvolvido com **Python + Streamlit**, integrado à **API gratuita da Groq**, permitindo conversar com **múltiplos modelos de linguagem de última geração**.

O foco do projeto é demonstrar:
- Organização de código
- Integração real com LLMs
- Interface profissional
- Boas práticas de desenvolvimento Python

---

## ✨ Funcionalidades

### 🤖 IA e Modelos
- Suporte a múltiplos modelos da Groq
- Alternância dinâmica entre modelos
- Streaming de respostas em tempo real

### 🎨 Interface
- Chat responsivo e limpo
- Sidebar com configurações avançadas
- Feedback visual claro para o usuário
- Interface amigável para uso diário

### ⚙️ Configurações
- Controle de temperatura
- Limite de tokens
- Streaming on/off
- Validação da API Key

### 📊 Extras
- Métricas básicas da sessão
- Histórico de mensagens
- Limpeza de conversa

---

## 🎬 Demonstração

### 🔐 Tela Inicial (Configuração da API)

Interface inicial solicitando a **API Key da Groq**, com seleção de modelo e parâmetros ajustáveis.

![Tela inicial do chatbot](assets/screenshots/chat-empty.jpg)

---

### 💬 Chat em Execução (Streaming em Tempo Real)

Conversa ativa utilizando o modelo **Llama 3.3 70B**, com resposta detalhada e streaming habilitado.

![Chat em execução](assets/screenshots/chat-active.jpg)

---

## 🚀 Instalação Rápida

### Pré-requisitos
- Python 3.10 ou superior
- pip
- Git (opcional)

### Passo a passo

```bash
# Clone o repositório
git clone https://github.com/duskkmusic/groq-chatbot.git
cd groq-chatbot

# Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

# Instale as dependências
pip install -r requirements.txt

# Execute a aplicação
streamlit run app.py
