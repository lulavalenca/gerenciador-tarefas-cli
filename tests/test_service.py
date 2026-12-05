from copy import deepcopy

import pytest
from gerenciador_tarefas_cli.service import (
    InvalidTaskTitleError,
    TaskNotFoundError,
    TaskService,
)

from gerenciador_tarefas_cli.models import Task


class InMemoryTaskRepository:
    """Repositório falso para testar o serviço sem arquivos ou terminal."""

    def __init__(self) -> None:
        self._tasks: list[Task] = []

    def load(self) -> list[Task]:
        """Retorna uma cópia das tarefas armazenadas em memória."""
        return deepcopy(self._tasks)

    def save(self, tasks: list[Task]) -> None:
        """Substitui o estado armazenado por uma cópia das tarefas."""
        self._tasks = deepcopy(tasks)


@pytest.fixture
def service() -> TaskService:
    """Cria um serviço isolado para cada teste."""
    return TaskService(InMemoryTaskRepository())


def test_adiciona_tarefa_com_titulo_valido(service: TaskService) -> None:
    task = service.add("Estudar testes com pytest")

    assert task.id == 1
    assert task.title == "Estudar testes com pytest"
    assert task.completed is False


@pytest.mark.parametrize("title", ["", "   "])
def test_rejeita_titulo_invalido_ao_adicionar(
    service: TaskService,
    title: str,
) -> None:
    with pytest.raises(InvalidTaskTitleError):
        service.add(title)


def test_lista_tarefas_cadastradas(service: TaskService) -> None:
    service.add("Estudar Python")
    service.add("Praticar testes")

    tasks = service.list_all()

    assert [(task.id, task.title, task.completed) for task in tasks] == [
        (1, "Estudar Python", False),
        (2, "Praticar testes", False),
    ]


def test_conclui_uma_tarefa(service: TaskService) -> None:
    task = service.add("Concluir exercício")

    completed_task = service.complete(task.id)

    assert completed_task.id == task.id
    assert completed_task.completed is True
    assert service.list_all()[0].completed is True


def test_remove_uma_tarefa(service: TaskService) -> None:
    task = service.add("Remover depois")

    service.delete(task.id)

    assert service.list_all() == []


def test_edita_o_titulo_de_uma_tarefa(service: TaskService) -> None:
    task = service.add("Título antigo")

    updated_task = service.update_title(task.id, "Título atualizado")

    assert updated_task.id == task.id
    assert updated_task.title == "Título atualizado"
    assert service.list_all()[0].title == "Título atualizado"


@pytest.mark.parametrize(
    ("operation", "arguments"),
    [
        ("complete", (999,)),
        ("delete", (999,)),
        ("update_title", (999, "Nova tarefa")),
    ],
)
def test_rejeita_id_inexistente(
    service: TaskService,
    operation: str,
    arguments: tuple[object, ...],
) -> None:
    with pytest.raises(TaskNotFoundError):
        getattr(service, operation)(*arguments)


@pytest.mark.parametrize("new_title", ["", "   "])
def test_rejeita_titulo_invalido_durante_edicao(
    service: TaskService,
    new_title: str,
) -> None:
    task = service.add("Título original")

    with pytest.raises(InvalidTaskTitleError):
        service.update_title(task.id, new_title)

    assert service.list_all()[0].title == "Título original"
