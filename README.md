# 📝 Gerenciador de Tarefas CLI

**Uma aplicação de linha de comando desenvolvida em Python para gerenciamento de tarefas, com persistência em JSON, arquitetura organizada e testes automatizados.**

![Python](https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&logoColor=white)
![Poetry](https://img.shields.io/badge/Dependency%20Manager-Poetry-60A5FA)
![Typer](https://img.shields.io/badge/CLI-Typer-7C3AED)
![Tests](https://img.shields.io/badge/Tests-34%20passing-2EA44F)
![Coverage](https://img.shields.io/badge/Coverage-99%25-success)

---

## 📌 Sobre o projeto

O **Gerenciador de Tarefas CLI** é um projeto desenvolvido para praticar fundamentos de Python e boas práticas de desenvolvimento de software por meio de uma aplicação executada diretamente pelo terminal.

A aplicação permite cadastrar, listar, concluir, editar e remover tarefas. Os dados são armazenados localmente em um arquivo JSON, mantendo as informações entre diferentes execuções.

O projeto utiliza separação de responsabilidades para organizar a interface de linha de comando, as regras de negócio e a persistência dos dados.

## ✨ Funcionalidades

- [x] Cadastrar novas tarefas.
- [x] Listar tarefas cadastradas.
- [x] Identificar tarefas pendentes e concluídas.
- [x] Marcar tarefas como concluídas.
- [x] Editar títulos de tarefas.
- [x] Remover tarefas.
- [x] Persistir dados em arquivo JSON.
- [x] Validar títulos e identificadores.
- [x] Tratar erros de armazenamento.
- [x] Exibir mensagens formatadas no terminal.

## 🛠️ Tecnologias

| Tecnologia | Utilização |
|---|---|
| Python 3.13+ | Linguagem principal |
| Poetry | Gerenciamento de dependências e ambiente |
| Typer | Construção da interface CLI |
| Rich | Formatação de mensagens e tabelas |
| JSON | Persistência local dos dados |
| Pytest | Testes automatizados |
| Pytest-Cov | Análise de cobertura |
| Ruff | Análise e padronização do código |
| Mypy | Verificação estática de tipos |

## 🏗️ Arquitetura

O projeto utiliza uma organização em camadas, separando responsabilidades:

```text
Interface CLI
     |
     v
TaskService
     |
     v
TaskRepository
     |
     v
Arquivo JSON
```

**Responsabilidades:**

- `cli.py`: recebe os comandos do usuário e apresenta os resultados.
- `service.py`: implementa as regras de negócio e validações.
- `repository.py`: define o contrato de persistência e implementa o armazenamento JSON.
- `models.py`: representa a entidade Task.

Essa organização facilita a manutenção, os testes e a evolução da aplicação.

## 📁 Estrutura do projeto

```text
gerenciador-tarefas-cli/
│
├── src/
│   └── gerenciador_tarefas_cli/
│       ├── __init__.py
│       ├── cli.py
│       ├── models.py
│       ├── repository.py
│       └── service.py
│
├── tests/
│   ├── __init__.py
│   ├── test_cli.py
│   ├── test_repository.py
│   └── test_service.py
│
├── .gitignore
├── .python-version
├── poetry.lock
├── pyproject.toml
└── README.md
```

O arquivo `tasks.json` é criado automaticamente durante a utilização da aplicação e armazena as tarefas cadastradas.

## ⚙️ Requisitos

- Python 3.13 ou superior.
- Poetry instalado.
- Git (opcional para clonar o repositório).

## 🚀 Instalação

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta:

```bash
cd gerenciador-tarefas-cli
```

Instale as dependências:

```bash
poetry install
```

O Poetry gerencia o ambiente virtual e instala as dependências declaradas no `pyproject.toml`.

## 💻 Como utilizar

Consulte os comandos disponíveis:

```bash
poetry run gerenciador-tarefas-cli --help
```

### Adicionar uma tarefa

```bash
poetry run gerenciador-tarefas-cli add "Estudar Python"
```

### Listar tarefas

```bash
poetry run gerenciador-tarefas-cli list
```

### Concluir uma tarefa

```bash
poetry run gerenciador-tarefas-cli complete 1
```

### Editar uma tarefa

```bash
poetry run gerenciador-tarefas-cli edit 1 "Estudar FastAPI"
```

### Remover uma tarefa

```bash
poetry run gerenciador-tarefas-cli delete 1
```

Os identificadores são numéricos e utilizados para localizar cada tarefa.

## 💾 Persistência de dados

As tarefas são armazenadas no arquivo `tasks.json`, no diretório de trabalho em que a aplicação é executada.

Exemplo da estrutura armazenada:

```json
[
    {
        "id": 1,
        "title": "Estudar Python",
        "completed": false
    },
    {
        "id": 2,
        "title": "Praticar SQL",
        "completed": true
    }
]
```

O campo `completed` representa o estado da tarefa:

- `false`: pendente.
- `true`: concluída.

## 🧪 Testes e qualidade

O projeto possui testes unitários e de integração utilizando pytest.

Execute todos os testes:

```bash
poetry run pytest -v
```

Verifique a cobertura:

```bash
poetry run pytest --cov=gerenciador_tarefas_cli --cov-report=term-missing
```

Execute o Ruff:

```bash
poetry run ruff check src tests
```

Execute o Mypy:

```bash
poetry run mypy src
```

### Resultados atuais

| Verificação | Resultado |
|---|---:|
| Testes automatizados | 34 aprovados |
| Cobertura total | 99% |
| Ruff | Sem problemas identificados |
| Mypy | Sem erros de tipagem |

*Resultados registrados durante a validação local do projeto.*

## 📚 Competências praticadas

- Programação estruturada e orientação a objetos.
- Classes, dataclasses e type hints.
- Funções, módulos e organização de pacotes.
- Tratamento de exceções.
- Interfaces de linha de comando.
- Separação de responsabilidades.
- Persistência de dados em JSON.
- Testes automatizados com pytest.
- Testes com `tmp_path` e `monkeypatch`.
- Verificação de qualidade com Ruff e Mypy.
- Gerenciamento de dependências com Poetry.
- Controle de versão com Git.

## ⚠️ Limitações conhecidas

- Armazenamento local em arquivo JSON.
- Não possui interface gráfica ou aplicação web.
- Não utiliza banco de dados relacional.
- Não possui autenticação ou gerenciamento multiusuário.
- O arquivo de dados é associado ao diretório de execução.

Essas limitações são compatíveis com o escopo de uma aplicação CLI de fundamentos Python.

## 🔭 Melhorias futuras

- Implementar filtros de tarefas.
- Adicionar prioridades e datas de vencimento.
- Permitir busca por título.
- Melhorar a experiência de interação no terminal.
- Avaliar persistência com SQLite em uma evolução futura.

## 👨‍💻 Objetivo educacional

Este projeto faz parte de uma jornada prática de desenvolvimento Backend com Python, com foco em construção de aplicações, qualidade de código, testes automatizados e organização de software.

---

**Desenvolvido como projeto de estudo e portfólio Python.**