# GitHub Actions Simples

[![Tests](https://github.com/joaopdevops/github-actions-simples/actions/workflows/tests.yml/badge.svg)](https://github.com/joaopdevops/github-actions-simples/actions/workflows/tests.yml)

Projeto simples em Python para aprender GitHub Actions e CI/CD.

## 📋 Sobre o Projeto

Este projeto contém uma função básica de adição em Python com testes automatizados usando pytest e GitHub Actions.

## 🚀 Funcionalidades

- Função `addition(a, b)` que soma dois números
- Testes unitários com pytest
- CI/CD com GitHub Actions

## 🛠️ Tecnologias

- Python 3.12
- pytest
- GitHub Actions

## 📦 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/joaopdevops/github-actions-simples.git
cd github-actions-simples
```

2. Crie um ambiente virtual:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 🧪 Executar Testes

```bash
pytest
```

## 📂 Estrutura do Projeto

```
.
├── .github/
│   └── workflows/
│       ├── tests.yml          # Workflow principal de testes
│       └── first-actions.yml  # Workflow com matrix strategy
├── addition.py                # Função principal
├── test_addition.py           # Testes unitários
├── requirements.txt           # Dependências do projeto
├── .gitignore                 # Arquivos ignorados pelo Git
└── README.md                  # Este arquivo
```

## 🔄 CI/CD

O projeto usa GitHub Actions com **dois workflows**:

### `tests.yml`
- Roda a cada push na branch `main`
- Roda em pull requests
- Testa apenas no Python 3.12

### `first-actions.yml`
- Roda em todos os pushes
- Usa **matrix strategy** para testar em Python 3.11, 3.12 e 3.13
- Garante compatibilidade com múltiplas versões

## 📝 Licença

Este é um projeto de estudos.
