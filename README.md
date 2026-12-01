# task_tracker_cli

A simple command-line task tracker. Add tasks, update them, and move them through `todo`, `in-progress`, and `done`. Tasks are stored in a JSON file in the current directory.

This project is built as a solution to the [roadmap.sh Task Tracker project](https://roadmap.sh/projects/task-tracker). The full specification is in [REQUIREMENTS.md](REQUIREMENTS.md).

## Features

- Add, update, and delete tasks
- Mark tasks as `in-progress` or `done`
- List all tasks, or filter by status (`todo`, `in-progress`, `done`)
- Store tasks in a JSON file that is created automatically if missing
- No external dependencies: only the standard library

## Installation

Requirements: Python 3.9+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone <repository-url>
cd task_tracker_cli
uv tool install .
task-cli --help
```

`uv tool install` installs `task-cli` in its own isolated environment and puts it on your `PATH`, so you can run it from any directory. Tasks are saved in the JSON file in the directory where you run the command, not in the project folder.

If you use `pipx` instead of `uv`, run `pipx install .` from the project folder.

### Update or remove

```bash
# After pulling new changes
uv tool install --reinstall .

# Uninstall
uv tool uninstall task-tracker-cli
```

### Development setup

For working on the code, install in editable mode so changes take effect without reinstalling:

```bash
uv venv
uv pip install -e .
```

Note: `uv tool install` and `uv pip install -e .` are separate installs. The first is for using the CLI; the second is for development. The `.venv/` folder is not tracked by git, so each machine needs its own install.

## Usage

```bash
# Add a task
task-cli add "Buy groceries"
# Output: Task added successfully (ID: 1)

# Update and delete
task-cli update 1 "Buy groceries and cook dinner"
task-cli delete 1

# Change status
task-cli mark-in-progress 1
task-cli mark-done 1

# List tasks
task-cli list                # all tasks
task-cli list todo           # not started
task-cli list in-progress    # being worked on
task-cli list done           # finished
```

## Task format

Tasks are saved as JSON:

```json
{
  "id": 1,
  "description": "Buy groceries",
  "status": "todo",
  "createdAt": "2026-01-01T10:00:00",
  "updatedAt": "2026-01-01T10:00:00"
}
```

## Project status

The project is in progress. See [REQUIREMENTS.md](REQUIREMENTS.md) for the full list of features and constraints.

## Contributing

1. Fork the repository and create a feature branch.
2. Make your change with tests.
3. Open a pull request.
