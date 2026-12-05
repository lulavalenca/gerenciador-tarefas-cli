import pytest

from gerenciador_tarefas_cli.models import Task
from gerenciador_tarefas_cli.repository import (
    JsonTaskRepository,
    TaskStorageError,
)


def test_load_retorna_lista_vazia_quando_arquivo_nao_existe(tmp_path):
    repository = JsonTaskRepository(tmp_path / "tasks.json")

    assert repository.load() == []


def test_save_e_load_preservam_as_tarefas(tmp_path):
    file_path = tmp_path / "tasks.json"
    repository = JsonTaskRepository(file_path)

    tasks = [
        Task(id=1, title="Estudar Python"),
        Task(id=2, title="Praticar SQL", completed=True),
    ]

    repository.save(tasks)

    assert repository.load() == tasks


def test_load_rejeita_json_invalido(tmp_path):
    file_path = tmp_path / "tasks.json"
    file_path.write_text("{json inválido", encoding="utf-8")
    repository = JsonTaskRepository(file_path)

    with pytest.raises(TaskStorageError):
        repository.load()


def test_load_rejeita_estrutura_que_nao_seja_lista(tmp_path):
    file_path = tmp_path / "tasks.json"
    file_path.write_text('{"id": 1}', encoding="utf-8")
    repository = JsonTaskRepository(file_path)

    with pytest.raises(TaskStorageError):
        repository.load()


def test_load_rejeita_item_que_nao_seja_objeto(tmp_path):
    file_path = tmp_path / "tasks.json"
    file_path.write_text("[1, 2, 3]", encoding="utf-8")
    repository = JsonTaskRepository(file_path)

    with pytest.raises(TaskStorageError):
        repository.load()


def test_load_rejeita_campos_com_tipos_invalidos(tmp_path):
    file_path = tmp_path / "tasks.json"
    file_path.write_text(
        '[{"id": "1", "title": "Estudar", "completed": false}]',
        encoding="utf-8",
    )
    repository = JsonTaskRepository(file_path)

    with pytest.raises(TaskStorageError):
        repository.load()
        
def test_save_rejeita_falha_de_gravacao(tmp_path, monkeypatch):
    file_path = tmp_path / "tasks.json"
    repository = JsonTaskRepository(file_path)

    def simulate_write_error(*args, **kwargs):
        raise OSError("Falha simulada de gravação")

    monkeypatch.setattr(type(file_path), "write_text", simulate_write_error)

    with pytest.raises(TaskStorageError):
        repository.save([Task(id=1, title="Estudar Python")])        