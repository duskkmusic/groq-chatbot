
# Informações do projeto
PROJECT_NAME = "Chatbot Profissional com Groq AI"
PROJECT_DESCRIPTION = "Chatbot inteligente com múltiplos modelos de IA de última geração"
VERSION = "1.0.0"

# Links úteis
GROQ_CONSOLE_URL = "https://console.groq.com/keys"
GITHUB_URL = "https://github.com/duskkmusic/groq-chatbot"
LINKEDIN_URL = "https://www.linkedin.com/in/bernardoantoniolli/"

# Configurações da página
PAGE_CONFIG = {
    "page_title": "Groq AI Chatbot",
    "page_icon": "🤖",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Modelos disponíveis
AVAILABLE_MODELS = {
    "Llama 3.3 70B": {
        "id": "llama-3.3-70b-versatile",
        "description": "Modelo mais poderoso, ideal para tarefas complexas",
        "parameters": "70B",
        "provider": "Meta"
    },
    "Llama 3.1 8B": {
        "id": "llama-3.1-8b-instant",
        "description": "Ultra-rápido, ideal para respostas simples",
        "parameters": "8B",
        "provider": "Meta"
    },
    "Mixtral 8x7B": {
        "id": "mixtral-8x7b-32768",
        "description": "Excelente para tarefas técnicas e código",
        "parameters": "8x7B",
        "provider": "Mistral AI"
    },
    "Gemma 2 9B": {
        "id": "gemma2-9b-it",
        "description": "Uso geral e multilíngue",
        "parameters": "9B",
        "provider": "Google"
    }
}

# Configurações padrão dos parâmetros
DEFAULT_TEMPERATURE = 0.7
DEFAULT_MAX_TOKENS = 1024
MIN_TEMPERATURE = 0.0
MAX_TEMPERATURE = 2.0
MIN_TOKENS = 256
MAX_TOKENS = 4096
TOKEN_STEP = 256

# Estilos CSS
CUSTOM_CSS = """
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stTextInput > div > div > input {
        border-radius: 10px;
    }
    .user-message {
        background-color: #e3f2fd;
        padding: 15px;
        border-radius: 15px;
        margin: 10px 0;
        border-left: 4px solid #2196F3;
        color: #1a1a1a;
    }
    .assistant-message {
        background-color: #f5f5f5;
        padding: 15px;
        border-radius: 15px;
        margin: 10px 0;
        border-left: 4px solid #4CAF50;
        color: #1a1a1a;
    }
    .user-message small,
    .assistant-message small {
        color: #666 !important;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
    </style>
"""
