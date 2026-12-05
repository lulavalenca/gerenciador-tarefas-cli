from gerenciador_tarefas_cli.models import Task
from gerenciador_tarefas_cli.repository import TaskRepository


class InvalidTaskTitleError(ValueError):
    """Erro para títulos de tarefas inválidos."""


class TaskNotFoundError(Exception):
    """Erro quando uma tarefa não é encontrada."""


class TaskService:
    """Gerencia as regras de negócio das tarefas."""

    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def add(self, title: str) -> Task:
        """Adiciona uma nova tarefa."""
        if not title.strip():
            raise InvalidTaskTitleError(
                "O título da tarefa não pode ser vazio."
            )

        tasks = self.repository.load()

        next_id = max(
            (task.id for task in tasks),
            default=0,
        ) + 1

        task = Task(
            id=next_id,
            title=title.strip(),
        )

        tasks.append(task)
        self.repository.save(tasks)

        return task

    def list_all(self) -> list[Task]:
        """Retorna todas as tarefas cadastradas."""
        return self.repository.load()

    def complete(self, task_id: int) -> Task:
        """Marca uma tarefa como concluída."""
        tasks = self.repository.load()

        for task in tasks:
            if task.id == task_id:
                task.completed = True
                self.repository.save(tasks)
                return task

        raise TaskNotFoundError(
            f"Tarefa com ID {task_id} não encontrada."
        )

    def delete(self, task_id: int) -> None:
        """Remove uma tarefa pelo ID."""
        tasks = self.repository.load()

        for index, task in enumerate(tasks):
            if task.id == task_id:
                tasks.pop(index)
                self.repository.save(tasks)
                return

        raise TaskNotFoundError(
            f"Tarefa com ID {task_id} não encontrada."
        )

    def update_title(self, task_id: int, new_title: str) -> Task:
        """Atualiza o título de uma tarefa."""
        if not new_title.strip():
            raise InvalidTaskTitleError(
                "O título da tarefa não pode ser vazio."
            )

        tasks = self.repository.load()

        for task in tasks:
            if task.id == task_id:
                task.title = new_title.strip()
                self.repository.save(tasks)
                return task

        raise TaskNotFoundError(
            f"Tarefa com ID {task_id} não encontrada."
        )