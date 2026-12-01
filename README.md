# task_tracker_cli

A simple command-line task tracker. Add tasks, update them, and move them through `todo`, `in-progress`, and `done`. Tasks are stored in a JSON file in the current directory.

This project is built as a solution to the [roadmap.sh Task Tracker project](https://roadmap.sh/projects/task-tracker). The full specification is in [REQUIREMENTS.md](REQUIREMENTS.md).

## Features

- Add, update, and delete tasks
- Mark tasks as `in-progress` or `done`
- List all tasks, or filter by status (`todo`, `in-progress`, `done`)
- Store tasks in a JSON file that is created automatically if missing
- No external dependencies: only the standard library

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
