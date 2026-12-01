# Task Tracker CLI: Requirements

> Project from [roadmap.sh](https://roadmap.sh/projects/task-tracker).

A command-line application that tracks what you need to do, what you have done, and what you are working on.

## Overview

The application:

- Runs from the command line.
- Accepts user actions and inputs as arguments.
- Stores tasks in a JSON file.

## Features

Users can:

- Add, update, and delete tasks.
- Mark a task as `in-progress` or `done`.
- List all tasks.
- List tasks that are `done`.
- List tasks that are not done (`todo`).
- List tasks that are `in-progress`.

## Constraints

- Use any programming language.
- Use **positional arguments** for user input.
- Store tasks in a **JSON file in the current directory**.
- Create the JSON file if it does not exist.
- Use the language's **native file system module** to read and write the JSON file.
- Do **not** use external libraries or frameworks.
- Handle errors and edge cases gracefully.

## Commands

| Command | Description |
| --- | --- |
| `task-cli add "<description>"` | Add a task. Prints `Task added successfully (ID: <id>)`. |
| `task-cli update <id> "<description>"` | Update the description of a task. |
| `task-cli delete <id>` | Delete a task. |
| `task-cli mark-in-progress <id>` | Set a task's status to `in-progress`. |
| `task-cli mark-done <id>` | Set a task's status to `done`. |
| `task-cli list` | List all tasks. |
| `task-cli list done` | List tasks with status `done`. |
| `task-cli list todo` | List tasks with status `todo`. |
| `task-cli list in-progress` | List tasks with status `in-progress`. |

### Example session

```bash
task-cli add "Buy groceries"
# Output: Task added successfully (ID: 1)

task-cli update 1 "Buy groceries and cook dinner"
task-cli mark-in-progress 1
task-cli mark-done 1
task-cli list done
task-cli delete 1
```

## Task properties

Each task is stored as a JSON object with these properties:

| Property | Type | Description |
| --- | --- | --- |
| `id` | number | Unique identifier for the task. |
| `description` | string | Short description of the task. |
| `status` | string | One of `todo`, `in-progress`, `done`. |
| `createdAt` | string | Date and time the task was created. |
| `updatedAt` | string | Date and time the task was last updated. |

Set all properties when a task is added. Update `updatedAt` (and any changed field) when a task is modified.

## Getting started

1. Choose a programming language and an editor.
2. Create the project directory and initialize Git.
3. Build a basic CLI structure that reads user input.
4. Implement features one at a time, testing each before moving on. Suggested order: `add`, `list`, `update`, `mark-in-progress` / `mark-done`, `delete`, and filtered lists.
5. After each feature, inspect the JSON file to confirm tasks are stored correctly.
6. Clean up the code, add comments where needed, and document usage in the README.
