"""Task management HTTP endpoints."""

from itertools import count

from flask import Blueprint, abort, jsonify, request

from app.services import ValidationError, validate_title

bp = Blueprint("tasks", __name__, url_prefix="/tasks")
_tasks: dict[int, dict] = {}
_ids = count(1)


def reset_store():
    """Clear the in-memory task store and restart task IDs."""
    global _ids
    _tasks.clear()
    _ids = count(1)


def _get_task_or_404(task_id: int):
    task = _tasks.get(task_id)
    if task is None:
        abort(404, description=f"task {task_id} not found")
    return task


@bp.get("")
def list_tasks():
    tasks = list(_tasks.values())
    done = request.args.get("done")
    if done is not None:
        if done not in ("true", "false"):
            abort(400, description="done must be 'true' or 'false'")
        wanted = done == "true"
        tasks = [task for task in tasks if task["done"] is wanted]
    return jsonify(tasks)


@bp.post("")
def create_task():
    payload = request.get_json(silent=True) or {}
    try:
        title = validate_title(payload.get("title"))
    except ValidationError as exc:
        abort(400, description=str(exc))

    task = {"id": next(_ids), "title": title, "done": False}
    _tasks[task["id"]] = task
    return jsonify(task), 201


@bp.get("/<int:task_id>")
def get_task(task_id: int):
    return jsonify(_get_task_or_404(task_id))


@bp.patch("/<int:task_id>/complete")
def complete_task(task_id: int):
    task = _get_task_or_404(task_id)
    task["done"] = True
    return jsonify(task)


@bp.delete("/<int:task_id>")
def delete_task(task_id: int):
    _get_task_or_404(task_id)
    del _tasks[task_id]
    return "", 204
