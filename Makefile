.PHONY: help install test run clean format lint docker-build docker-run

PYTHON := python
PIP := pip
PYTEST := pytest
BLACK := black
FLAKE8 := flake8

help:
	@echo "Comandos disponíveis:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install:
	$(PIP) install -r requirements.txt

install-dev:
	$(PIP) install -r requirements.txt
	$(PIP) install pytest pytest-cov black flake8 mypy isort bandit

test:
	$(PYTEST) -v

test-cov:
	$(PYTEST) --cov=src --cov-report=html --cov-report=term

test-watch:
	$(PYTEST) -f

run:
	streamlit run app.py

format:
	$(BLACK) .
	isort .

lint:
	$(FLAKE8) src/ components/ tests/
	$(BLACK) --check .
	isort --check-only .

type-check:
	mypy src/ --ignore-missing-imports

security:
	bandit -r src/ -f screen

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +
	find . -type f -name ".coverage" -delete

docker-build:
	docker build -t groq-chatbot:latest .

docker-run:
	docker run -p 8501:8501 --env-file .env groq-chatbot:latest

docker-compose-up:
	docker-compose up -d

docker-compose-down:
	docker-compose down

docker-compose-logs:
	docker-compose logs -f

setup:
	python -m venv venv
	@echo "Ative o ambiente virtual:"
	@echo "  Windows: venv\\Scripts\\activate"
	@echo "  Linux/Mac: source venv/bin/activate"
	@echo "Depois execute: make install-dev"

check: lint test

all: clean install test

deploy-streamlit:
	@echo "1. Faça push para o GitHub"
	@echo "2. Acesse share.streamlit.io"
	@echo "3. Configure os secrets com GROQ_API_KEY"

backup-data:
	tar -czf backup-data-$$(date +%Y%m%d_%H%M%S).tar.gz data/

requirements-update:
	$(PIP) freeze > requirements.txt

venv:
	$(PYTHON) -m venv venv
	@echo "Ambiente virtual criado! Ative com:"
	@echo "  Windows: venv\\Scripts\\activate"
	@echo "  Linux/Mac: source venv/bin/activate"
