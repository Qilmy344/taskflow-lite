import pytest
from taskflow.store import TaskStore
import tempfile, os

@pytest.fixture
def store(tmp_path, monkeypatch):
    monkeypatch.setattr("taskflow.store.DATA_FILE", tmp_path / "tasks.json")
    return TaskStore()

def test_add_task(store):
    task = store.add("Test task", priority=1, due="2026-07-01")
    assert task["id"] == 1
    assert task["title"] == "Test task"
    assert task["priority"] == 1

def test_list_tasks(store):
    store.add("Task A")
    store.add("Task B")
    assert len(store.list()) == 2

def test_complete_task(store):
    store.add("Task A")
    store.complete(1)
    assert len(store.list(show_done=False)) == 0
    assert len(store.list(show_done=True)) == 1

def test_stats(store):
    store.add("A", priority=1)
    store.add("B", priority=2)
    store.complete(1)
    stats = store.get_stats()
    assert stats["total"] == 2
    assert stats["done"] == 1
