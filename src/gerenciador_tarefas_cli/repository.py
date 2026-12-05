import json
from pathlib import Path
from typing import Protocol

from gerenciador_tarefas_cli.models import Task


class TaskStorageError(Exception):
    """Erro ao carregar ou salvar tarefas."""


class TaskRepository(Protocol):
    """Contrato para os repositórios de tarefas."""

    def load(self) -> list[Task]:
        """Carrega as tarefas armazenadas."""
        ...

    def save(self, tasks: list[Task]) -> None:
        """Salva a lista de tarefas."""
        ...


class JsonTaskRepository:
    """Armazena tarefas em um arquivo JSON."""

    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path

    def load(self) -> list[Task]:
        """Carrega tarefas do arquivo JSON."""
        if not self.file_path.exists():
            return []

        try:
            data = json.loads(
                self.file_path.read_text(encoding="utf-8")
            )
        except (OSError, json.JSONDecodeError) as error:
            raise TaskStorageError(
                "Não foi possível ler o arquivo de tarefas."
            ) from error

        if not isinstance(data, list):
            raise TaskStorageError(
                "A estrutura do arquivo JSON deve ser uma lista."
            )

        tasks = []

        for item in data:
            if not isinstance(item, dict):
                raise TaskStorageError(
                    "Cada tarefa deve ser um objeto JSON."
                )

            task_id = item.get("id")
            title = item.get("title")
            completed = item.get("completed")

            if (
                not isinstance(task_id, int)
                or isinstance(task_id, bool)
                or not isinstance(title, str)
                or not isinstance(completed, bool)
            ):
                raise TaskStorageError(
                    "Os dados de uma tarefa estão inválidos."
                )

            tasks.append(
                Task(
                    id=task_id,
                    title=title,
                    completed=completed,
                )
            )

        return tasks

    def save(self, tasks: list[Task]) -> None:
        """Salva tarefas no arquivo JSON."""
        data = [
            {
                "id": task.id,
                "title": task.title,
                "completed": task.completed,
            }
            for task in tasks
        ]

        try:
            self.file_path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            self.file_path.write_text(
                json.dumps(
                    data,
                    ensure_ascii=False,
                    indent=4,
                ),
                encoding="utf-8",
            )
        except OSError as error:
            raise TaskStorageError(
                "Não foi possível salvar o arquivo de tarefas."
            ) from error