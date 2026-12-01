from __future__ import annotations

from datetime import datetime

STATUS_TODO = "todo"


def _now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def add_task(tasks: list[dict], description: str) -> dict:
    """Append a new task with the next free id and return it."""
    next_id = max((task["id"] for task in tasks), default=0) + 1
    now = _now()
    task = {
        "id": next_id,
        "description": description,
        "status": STATUS_TODO,
        "createdAt": now,
        "updatedAt": now,
    }
    tasks.append(task)
    return task


def update_task(tasks: list[dict], task_id: int, **changes) -> dict | None:
    """Apply the given field changes to a task and refresh updatedAt. Returns None if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            task.update(changes)
            task["updatedAt"] = _now()
            return task
    return None


def delete_task(tasks: list[dict], task_id: int) -> bool:
    """Remove a task from the list in place. Returns False if it does not exist."""
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[index]
            return True
    return False
