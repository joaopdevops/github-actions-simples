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
pip install pytest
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
│       └── tests.yml          # Workflow do GitHub Actions
├── addition.py                # Função principal
├── test_addition.py           # Testes unitários
├── .gitignore                 # Arquivos ignorados pelo Git
└── README.md                  # Este arquivo
```

## 🔄 CI/CD

O projeto usa GitHub Actions para executar testes automaticamente:
- Roda a cada push na branch `main`
- Roda em pull requests
- Executa todos os testes com pytest

## 📝 Licença

Este é um projeto de estudos.
