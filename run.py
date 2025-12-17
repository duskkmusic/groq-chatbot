#!/usr/bin/env python
"""
Script para executar o chatbot com verificações de ambiente
"""

import sys
import os
import subprocess
from pathlib import Path


def check_python_version():
    """Verifica versão do Python"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print(f"❌ Python 3.10+ é necessário. Versão atual: {version.major}.{version.minor}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True


def check_dependencies():
    """Verifica se dependências estão instaladas"""
    required = ['streamlit', 'groq', 'dotenv']
    missing = []

    for package in required:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} não encontrado")
            missing.append(package)

    if missing:
        print(f"\n⚠️  Instale as dependências faltantes:")
        print(f"pip install -r requirements.txt")
        return False

    return True


def check_api_key():
    """Verifica se API key está configurada"""
    from dotenv import load_dotenv
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")
    if api_key and api_key.startswith("gsk_"):
        print("✅ GROQ_API_KEY configurada")
        return True
    else:
        print("⚠️  GROQ_API_KEY não encontrada (pode inserir na interface)")
        return True  # Não bloqueia execução


def check_structure():
    """Verifica estrutura de pastas"""
    required_dirs = ['src', 'components', 'assets', 'data']

    for dir_name in required_dirs:
        if Path(dir_name).exists():
            print(f"✅ {dir_name}/")
        else:
            print(f"⚠️  {dir_name}/ não encontrada")


def run_streamlit():
    """Executa o Streamlit"""
    print("\n" + "="*60)
    print("🚀 Iniciando Groq AI Chatbot...")
    print("="*60 + "\n")

    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port=8501",
            "--server.address=localhost"
        ])
    except KeyboardInterrupt:
        print("\n\n👋 Chatbot encerrado pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro ao executar: {e}")


def main():
    """Função principal"""
    print("🔍 Verificando ambiente...\n")

    # Verificações
    checks = [
        ("Python 3.10+", check_python_version()),
        ("Dependências", check_dependencies()),
    ]

    # API key (não crítico)
    check_api_key()

    print("\n📁 Estrutura:")
    check_structure()

    # Se alguma verificação crítica falhou
    if not all(result for _, result in checks):
        print("\n❌ Corrija os erros acima antes de continuar")
        sys.exit(1)

    print("\n" + "="*60)
    print("✅ Todas as verificações passaram!")
    print("="*60)

    # Executar
    try:
        run_streamlit()
    except Exception as e:
        print(f"\n❌ Erro fatal: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
