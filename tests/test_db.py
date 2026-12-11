"""Unit tests of the storage layer; no database is needed here."""

from app.db import MemoryStore, make_store, memory_store


def test_make_store_falls_back_to_memory_without_a_url():
    assert isinstance(make_store(None), MemoryStore)
    assert isinstance(make_store(""), MemoryStore)
    assert make_store(None) is memory_store()


def test_make_store_selects_postgres_when_a_url_is_given(monkeypatch):
    seen = {}

    class FakePostgresStore:
        def __init__(self, url: str) -> None:
            seen["url"] = url

    monkeypatch.setattr("app.db.PostgresStore", FakePostgresStore)
    store = make_store("postgresql://user:pw@db:5432/tasktracker")
    assert isinstance(store, FakePostgresStore)
    assert seen["url"].endswith("/tasktracker")


def test_memory_store_round_trip():
    store = MemoryStore()
    task = store.create("write app/db.py")
    assert task == {"id": 1, "title": "write app/db.py", "done": False}
    assert store.get(task["id"]) == task
    assert store.list() == [task]
    assert store.complete(task["id"])["done"] is True
    assert store.delete(task["id"]) is True


def test_memory_store_reports_unknown_identifiers():
    store = MemoryStore()
    assert store.get(404) is None
    assert store.complete(404) is None
    assert store.delete(404) is False


def test_memory_store_reset_restarts_the_identifiers():
    store = MemoryStore()
    store.create("first")
    store.reset()
    assert store.list() == []
    assert store.create("again")["id"] == 1


def test_memory_store_returns_copies_of_its_rows():
    store = MemoryStore()
    task = store.create("do not mutate me")
    store.list()[0]["title"] = "mutated"
    assert store.get(task["id"])["title"] == "do not mutate me"
