from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from gerenciador_tarefas_cli.repository import (
    JsonTaskRepository,
    TaskStorageError,
)
from gerenciador_tarefas_cli.service import (
    InvalidTaskTitleError,
    TaskNotFoundError,
    TaskService,
)

app = typer.Typer(
    name="gerenciador",
    help="Aplicação CLI para gerenciamento de tarefas.",
)

console = Console()

repository = JsonTaskRepository(file_path=Path("tasks.json"))
service = TaskService(repository=repository)


def handle_error(error: Exception) -> None:
    """Exibe erros da aplicação no terminal."""
    console.print(f"[bold red]Erro:[/bold red] {error}")
    raise typer.Exit(code=1)


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context) -> None:
    """Inicia o Gerenciador de Tarefas."""
    if ctx.invoked_subcommand is None:
        console.print(
            "[bold green]Gerenciador de Tarefas CLI iniciado![/bold green]"
        )
        console.print("Utilize --help para consultar os comandos disponíveis.")


@app.command()
def add(title: str) -> None:
    """Adiciona uma nova tarefa."""
    try:
        task = service.add(title)
        console.print(
            f"[green]Tarefa {task.id} adicionada:[/green] {task.title}"
        )
    except (InvalidTaskTitleError, TaskStorageError) as error:
        handle_error(error)


@app.command(name="list")
def list_tasks() -> None:
    """Lista todas as tarefas."""
    try:
        tasks = service.list_all()

        if not tasks:
            console.print("[yellow]Nenhuma tarefa cadastrada.[/yellow]")
            return

        table = Table(title="Minhas tarefas")
        table.add_column("ID", justify="right")
        table.add_column("Título")
        table.add_column("Status")

        for task in tasks:
            status = (
                "[green]Concluída[/green]"
                if task.completed
                else "[yellow]Pendente[/yellow]"
            )
            table.add_row(str(task.id), task.title, status)

        console.print(table)

    except TaskStorageError as error:
        handle_error(error)


@app.command()
def complete(task_id: int) -> None:
    """Marca uma tarefa como concluída."""
    try:
        task = service.complete(task_id)
        console.print(
            f"[green]Tarefa {task.id} concluída:[/green] {task.title}"
        )
    except (TaskNotFoundError, TaskStorageError) as error:
        handle_error(error)


@app.command()
def edit(task_id: int, new_title: str) -> None:
    """Edita o título de uma tarefa."""
    try:
        task = service.update_title(task_id, new_title)
        console.print(
            f"[green]Tarefa {task.id} atualizada:[/green] {task.title}"
        )
    except (
        InvalidTaskTitleError,
        TaskNotFoundError,
        TaskStorageError,
    ) as error:
        handle_error(error)


@app.command()
def delete(task_id: int) -> None:
    """Remove uma tarefa."""
    try:
        service.delete(task_id)
        console.print(
            f"[green]Tarefa {task_id} removida com sucesso![/green]"
        )
    except (TaskNotFoundError, TaskStorageError) as error:
        handle_error(error)


if __name__ == "__main__":
    app()