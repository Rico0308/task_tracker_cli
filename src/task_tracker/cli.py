import argparse
import sys

from task_tracker import commands, storage

STATUSES = ["todo", "in-progress", "done"]


def _not_found(task_id: int) -> int:
    print(f"Error: task {task_id} not found", file=sys.stderr)
    return 1


def _set_status(task_id: int, status: str) -> int:
    tasks = storage.load_tasks()
    if commands.update_task(tasks, task_id, status=status) is None:
        return _not_found(task_id)
    storage.save_tasks(tasks)
    print(f"Task {task_id} marked as {status}")
    return 0


def handle_add(args) -> int:
    tasks = storage.load_tasks()
    try:
        task = commands.add_task(tasks, args.description)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    storage.save_tasks(tasks)
    print(f"Task added successfully (ID: {task['id']})")
    return 0


def handle_update(args) -> int:
    tasks = storage.load_tasks()
    try:
        updated = commands.update_task(tasks, args.id, description=args.description)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    if updated is None:
        return _not_found(args.id)
    storage.save_tasks(tasks)
    print(f"Task {args.id} updated successfully")
    return 0


def handle_delete(args) -> int:
    tasks = storage.load_tasks()
    if not commands.delete_task(tasks, args.id):
        return _not_found(args.id)
    storage.save_tasks(tasks)
    print(f"Task {args.id} deleted successfully")
    return 0


def handle_mark_in_progress(args) -> int:
    return _set_status(args.id, "in-progress")


def handle_mark_done(args) -> int:
    return _set_status(args.id, "done")


def handle_list(args) -> int:
    tasks = storage.load_tasks()
    if args.status:
        tasks = [task for task in tasks if task["status"] == args.status]
    for task in tasks:
        print(f"[{task['id']}] ({task['status']}) {task['description']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="task-cli",
        description="Track tasks from the command line. Tasks are stored in tasks.json in the current directory.",
        epilog=(
            "examples:\n"
            '  task-cli add "Buy groceries"\n'
            '  task-cli update 1 "Buy groceries and cook dinner"\n'
            "  task-cli mark-in-progress 1\n"
            "  task-cli mark-done 1\n"
            "  task-cli list\n"
            "  task-cli list done\n"
            "  task-cli delete 1\n"
            "\n"
            "Run 'task-cli <command> -h' for help on a command."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(
        dest="command", required=True, metavar="<command>"
    )

    add = subparsers.add_parser("add", help='Add a task: add "<description>"')
    add.add_argument("description", help="what needs to be done (use quotes)")
    add.set_defaults(func=handle_add)

    update = subparsers.add_parser(
        "update", help='Update a task description: update <id> "<description>"'
    )
    update.add_argument("id", type=int, help="id of the task")
    update.add_argument("description", help="new description (use quotes)")
    update.set_defaults(func=handle_update)

    delete = subparsers.add_parser("delete", help="Delete a task: delete <id>")
    delete.add_argument("id", type=int, help="id of the task")
    delete.set_defaults(func=handle_delete)

    in_progress = subparsers.add_parser(
        "mark-in-progress", help="Mark a task as in-progress: mark-in-progress <id>"
    )
    in_progress.add_argument("id", type=int, help="id of the task")
    in_progress.set_defaults(func=handle_mark_in_progress)

    done = subparsers.add_parser(
        "mark-done", help="Mark a task as done: mark-done <id>"
    )
    done.add_argument("id", type=int, help="id of the task")
    done.set_defaults(func=handle_mark_done)

    list_ = subparsers.add_parser(
        "list", help="List tasks, optionally filtered: list [todo|in-progress|done]"
    )
    list_.add_argument(
        "status", nargs="?", choices=STATUSES, help="only show tasks with this status"
    )
    list_.set_defaults(func=handle_list)

    return parser


def main() -> int:
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
