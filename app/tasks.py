"""REST endpoints for tasks; the store is chosen by create_app()."""

from flask import Blueprint, abort, current_app, jsonify, request

from app.db import memory_store
from app.services import ValidationError, validate_title

bp = Blueprint("tasks", __name__, url_prefix="/tasks")


def _store():
    """The store of the application serving the current request."""
    return current_app.extensions["store"]


def reset_store() -> None:
    """Empty the in-memory store and restart ids (used by the tests).

    The tests always run against the in-memory store (conftest.py forces
    DATABASE_URL to None), so this never touches a real database.
    """
    memory_store().reset()


def _get_task_or_404(task_id: int) -> dict:
    task = _store().get(task_id)
    if task is None:
        abort(404, description=f"task {task_id} not found")
    return task


@bp.get("")
def list_tasks():
    tasks = _store().list()
    done = request.args.get("done")
    if done is not None:
        if done not in ("true", "false"):
            abort(400, description="done must be 'true' or 'false'")
        wanted = done == "true"
        tasks = [t for t in tasks if t["done"] is wanted]
    return jsonify(tasks)


@bp.get("/<int:task_id>")
def get_task(task_id: int):
    return jsonify(_get_task_or_404(task_id))


@bp.post("")
def create_task():
    payload = request.get_json(silent=True) or {}
    try:
        title = validate_title(payload.get("title"))
    except ValidationError as exc:
        abort(400, description=str(exc))
    return jsonify(_store().create(title)), 201


@bp.patch("/<int:task_id>/complete")
def complete_task(task_id: int):
    task = _store().complete(task_id)
    if task is None:
        abort(404, description=f"task {task_id} not found")
    return jsonify(task)


@bp.delete("/<int:task_id>")
def delete_task(task_id: int):
    if not _store().delete(task_id):
        abort(404, description=f"task {task_id} not found")
    return "", 204
