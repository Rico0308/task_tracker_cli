from __future__ import annotations

import json
import os
from pathlib import Path

STORAGE_FILENAME = "tasks.json"


def get_storage_path() -> Path:
    """
    Path to the JSON storage file, located in the current working directory.

    Resolved on every call so it follows the directory the command runs from.
    """
    return Path.cwd() / STORAGE_FILENAME


def load_tasks() -> list[dict]:
    """Read every stored task. Creates an empty storage file if none exists."""
    path = get_storage_path()
    if not path.exists():
        _write(path, [])
        return []
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks: list[dict]) -> None:
    """Replace the stored tasks with the given list."""
    _write(get_storage_path(), tasks)


def _write(path: Path, data: list[dict]) -> None:
    """Write JSON to a temporary file and move it into place, so a crash never leaves a half-written file."""
    temp_path = path.with_suffix(".json.tmp")
    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
        file.write("\n")
    os.replace(temp_path, path)
