import pytest
import storage
from service import add_task

@pytest.fixture
def temp_storage(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "tasks.json")

def test_first_task_gets_id_1(temp_storage):
    task = add_task("Clean room", "medium")
    assert task.id == 1
    assert task.title == "Clean room"
