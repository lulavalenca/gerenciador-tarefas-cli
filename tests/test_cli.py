import json

from typer.testing import CliRunner

from gerenciador_tarefas_cli.cli import app

runner = CliRunner()


def test_comando_principal_exibe_mensagem():
    result = runner.invoke(app)

    assert result.exit_code == 0
    assert "Gerenciador de Tarefas CLI iniciado!" in result.output


def test_comando_help_exibe_ajuda():
    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "add" in result.output
    assert "list" in result.output
    assert "complete" in result.output
    assert "edit" in result.output
    assert "delete" in result.output


def test_adiciona_tarefa_e_persiste_no_json(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["add", "Estudar Python"])

    assert result.exit_code == 0
    assert "Tarefa 1 adicionada" in result.output

    data = json.loads((tmp_path / "tasks.json").read_text(encoding="utf-8"))

    assert data == [
        {
            "id": 1,
            "title": "Estudar Python",
            "completed": False,
        }
    ]


def test_lista_tarefa_cadastrada(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    runner.invoke(app, ["add", "Estudar Python"])
    result = runner.invoke(app, ["list"])

    assert result.exit_code == 0
    assert "Estudar Python" in result.output
    assert "Pendente" in result.output


def test_conclui_tarefa(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    runner.invoke(app, ["add", "Estudar Python"])
    result = runner.invoke(app, ["complete", "1"])

    assert result.exit_code == 0
    assert "concluída" in result.output

    data = json.loads((tmp_path / "tasks.json").read_text(encoding="utf-8"))
    assert data[0]["completed"] is True


def test_edita_titulo_da_tarefa(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    runner.invoke(app, ["add", "Estudar Python"])
    result = runner.invoke(app, ["edit", "1", "Estudar FastAPI"])

    assert result.exit_code == 0
    assert "Estudar FastAPI" in result.output

    data = json.loads((tmp_path / "tasks.json").read_text(encoding="utf-8"))
    assert data[0]["title"] == "Estudar FastAPI"


def test_remove_tarefa(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    runner.invoke(app, ["add", "Estudar Python"])
    result = runner.invoke(app, ["delete", "1"])

    assert result.exit_code == 0
    assert "removida com sucesso" in result.output

    data = json.loads((tmp_path / "tasks.json").read_text(encoding="utf-8"))
    assert data == []


def test_rejeita_titulo_vazio(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["add", "   "])

    assert result.exit_code == 1
    assert "título da tarefa não pode ser vazio" in result.output


def test_rejeita_id_inexistente(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["complete", "999"])

    assert result.exit_code != 0
    assert "não encontrada" in result.output
    
def test_lista_tarefa_concluida(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    runner.invoke(app, ["add", "Estudar Python"])
    runner.invoke(app, ["complete", "1"])

    result = runner.invoke(app, ["list"])

    assert result.exit_code == 0
    assert "Concluída" in result.output


def test_rejeita_edicao_com_titulo_vazio(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    runner.invoke(app, ["add", "Estudar Python"])
    result = runner.invoke(app, ["edit", "1", "   "])

    assert result.exit_code != 0
    assert "título da tarefa não pode ser vazio" in result.output


def test_rejeita_edicao_de_id_inexistente(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["edit", "999", "Novo título"])

    assert result.exit_code != 0
    assert "não encontrada" in result.output


def test_rejeita_remocao_de_id_inexistente(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["delete", "999"])

    assert result.exit_code != 0
    assert "não encontrada" in result.output


def test_lista_retorna_erro_com_json_invalido(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "tasks.json").write_text(
        "{json inválido",
        encoding="utf-8",
    )

    result = runner.invoke(app, ["list"])

    assert result.exit_code != 0
    assert "Erro:" in result.output    
    
def test_lista_sem_tarefas_exibe_mensagem(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["list"])

    assert result.exit_code == 0
    assert "Nenhuma tarefa cadastrada." in result.output    
    