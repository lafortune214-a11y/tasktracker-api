"""Task storage: PostgreSQL when DATABASE_URL is set, memory otherwise."""

from itertools import count

# SQL database structure
SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id    serial  PRIMARY KEY,
    title text    NOT NULL,
    done  boolean NOT NULL DEFAULT false
)
"""

# SQL queries
LIST_SQL = "SELECT id, title, done FROM tasks ORDER BY id"

GET_SQL = "SELECT id, title, done FROM tasks WHERE id = %s"

CREATE_SQL = """
INSERT INTO tasks (title) VALUES (%s)
RETURNING id, title, done
"""

COMPLETE_SQL = """
UPDATE tasks SET done = true WHERE id = %s
RETURNING id, title, done
"""

DELETE_SQL = "DELETE FROM tasks WHERE id = %s RETURNING id"


def _driver():
    """Import and return psycopg and dict_row."""
    import psycopg
    from psycopg.rows import dict_row

    return psycopg, dict_row


# --------------------------------------------------
# MEMORY STORAGE
# --------------------------------------------------


class MemoryStore:
    """Tasks stored in memory."""

    def __init__(self) -> None:
        self._tasks: dict[int, dict] = {}
        self._ids = count(1)

    def reset(self) -> None:
        """Clear tasks and restart identifiers."""
        self._tasks.clear()
        self._ids = count(1)

    def list(self) -> list[dict]:
        return [dict(task) for task in self._tasks.values()]

    def get(self, task_id: int) -> dict | None:
        task = self._tasks.get(task_id)
        return dict(task) if task is not None else None

    def create(self, title: str) -> dict:
        task = {"id": next(self._ids), "title": title, "done": False}
        self._tasks[task["id"]] = task
        return dict(task)

    def complete(self, task_id: int) -> dict | None:
        task = self._tasks.get(task_id)

        if task is None:
            return None

        task["done"] = True
        return dict(task)

    def delete(self, task_id: int) -> bool:
        return self._tasks.pop(task_id, None) is not None


# --------------------------------------------------
# POSTGRESQL STORAGE
# --------------------------------------------------


class PostgresStore:
    """Tasks stored in PostgreSQL."""

    def __init__(self, url: str) -> None:
        self.url = url

        # Create the table safely, even with multiple workers.
        with self._connect() as conn:
            conn.execute("SELECT pg_advisory_xact_lock(1)")
            conn.execute(SCHEMA)

    def _connect(self):
        """Create a PostgreSQL connection returning dictionaries."""
        psycopg, dict_row = _driver()

        return psycopg.connect(self.url, row_factory=dict_row)

    def list(self) -> list[dict]:
        """Return all tasks."""
        with self._connect() as conn:
            return conn.execute(LIST_SQL).fetchall()

    def get(self, task_id: int) -> dict | None:
        """Find one task by ID."""
        with self._connect() as conn:
            return conn.execute(GET_SQL, (task_id,)).fetchone()

    def create(self, title: str) -> dict:
        """Create a new task."""
        with self._connect() as conn:
            return conn.execute(CREATE_SQL, (title,)).fetchone()

    def complete(self, task_id: int) -> dict | None:
        """Mark a task as completed."""
        with self._connect() as conn:
            return conn.execute(COMPLETE_SQL, (task_id,)).fetchone()

    def delete(self, task_id: int) -> bool:
        """Delete a task and return whether it existed."""
        with self._connect() as conn:
            result = conn.execute(DELETE_SQL, (task_id,))
            return result.fetchone() is not None

    def reset(self) -> None:
        """Clear the database and restart task IDs."""
        with self._connect() as conn:
            conn.execute("TRUNCATE tasks RESTART IDENTITY")


# --------------------------------------------------
# SHARED MEMORY STORE AND STORAGE SELECTION
# --------------------------------------------------

_memory = MemoryStore()


def memory_store() -> MemoryStore:
    """Return the shared in-memory store."""
    return _memory


def make_store(url: str | None) -> MemoryStore | PostgresStore:
    """Choose PostgreSQL or memory storage."""
    if url:
        return PostgresStore(url)

    return _memory
