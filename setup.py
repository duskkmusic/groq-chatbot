#!/usr/bin/env python
"""
Script de setup automático do projeto
Cria toda a estrutura necessária
"""

import os
import sys
from pathlib import Path


def create_directory(path):
    """Cria diretório se não existir"""
    Path(path).mkdir(parents=True, exist_ok=True)
    print(f"✅ Criado: {path}/")


def create_file(path, content=""):
    """Cria arquivo se não existir"""
    filepath = Path(path)
    if not filepath.exists():
        filepath.parent.mkdir(parents=True, exist_ok=True)
        filepath.write_text(content, encoding='utf-8')
        print(f"✅ Criado: {path}")
    else:
        print(f"⏭️  Já existe: {path}")


def setup_project_structure():
    """Cria estrutura completa do projeto"""

    print("="*60)
    print("🚀 SETUP DO PROJETO GROQ CHATBOT")
    print("="*60 + "\n")

    # Diretórios
    print("📁 Criando diretórios...\n")
    directories = [
        "src",
        "components",
        "assets/images",
        "data",
        "tests",
        "docs",
        ".streamlit",
        ".github/workflows"
    ]

    for directory in directories:
        create_directory(directory)

    print()

    # Arquivos __init__.py
    print("📄 Criando arquivos __init__.py...\n")
    init_files = [
        ("src/__init__.py", '''"""
Módulo principal do chatbot
"""

from .chatbot import GroqChatbot
from .config import *
from .utils import *

__version__ = "1.0.0"
__all__ = ['GroqChatbot']
'''),
        ("components/__init__.py", '''"""
Componentes da interface Streamlit
"""

from .sidebar import render_sidebar
from .chat_display import render_chat_history
from .metrics import render_metrics

__all__ = ['render_sidebar', 'render_chat_history', 'render_metrics']
'''),
        ("tests/__init__.py", '''"""
Testes unitários do projeto
"""
'''),
    ]

    for filepath, content in init_files:
        create_file(filepath, content)

    print()

    # Arquivo .gitkeep para pasta data
    print("📄 Criando arquivos de configuração...\n")
    create_file("data/.gitkeep", "# Mantém pasta vazia no Git\n")

    print()

    # Verificar se arquivos principais existem
    print("🔍 Verificando arquivos principais...\n")
    essential_files = [
        "app.py",
        "requirements.txt",
        "README.md",
        ".gitignore",
        "src/chatbot.py",
        "src/config.py",
        "src/utils.py",
    ]

    missing_files = []
    for filepath in essential_files:
        if Path(filepath).exists():
            print(f"✅ {filepath}")
        else:
            print(f"⚠️  FALTANDO: {filepath}")
            missing_files.append(filepath)

    print("\n" + "="*60)

    if missing_files:
        print("⚠️  ATENÇÃO: Alguns arquivos essenciais estão faltando!")
        print("\nArquivos faltando:")
        for f in missing_files:
            print(f"  - {f}")
        print("\nCopie os arquivos dos artifacts antes de continuar.")
    else:
        print("✅ Estrutura completa criada com sucesso!")
        print("\n📋 Próximos passos:")
        print("  1. python -m venv venv")
        print("  2. source venv/bin/activate  (Linux/Mac)")
        print("     venv\\Scripts\\activate     (Windows)")
        print("  3. pip install -r requirements.txt")
        print("  4. streamlit run app.py")

    print("="*60)


def check_python_version():
    """Verifica versão do Python"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print(f"❌ ERRO: Python 3.10+ é necessário")
        print(f"   Versão atual: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True


def main():
    """Função principal"""
    print("\n🔍 Verificando Python...\n")

    if not check_python_version():
        print("\nPor favor, instale Python 3.10 ou superior")
        print("Download: https://python.org/downloads")
        sys.exit(1)

    print()

    try:
        setup_project_structure()
    except Exception as e:
        print(f"\n❌ Erro durante o setup: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
