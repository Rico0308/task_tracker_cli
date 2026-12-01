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
    task = commands.add_task(tasks, args.description)
    storage.save_tasks(tasks)
    print(f"Task added successfully (ID: {task['id']})")
    return 0


def handle_update(args) -> int:
    tasks = storage.load_tasks()
    if commands.update_task(tasks, args.id, description=args.description) is None:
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
    parser = argparse.ArgumentParser(prog="task-cli")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add = subparsers.add_parser("add", help="Add a task")
    add.add_argument("description")
    add.set_defaults(func=handle_add)

    update = subparsers.add_parser("update", help="Update a task description")
    update.add_argument("id", type=int)
    update.add_argument("description")
    update.set_defaults(func=handle_update)

    delete = subparsers.add_parser("delete", help="Delete a task")
    delete.add_argument("id", type=int)
    delete.set_defaults(func=handle_delete)

    in_progress = subparsers.add_parser(
        "mark-in-progress", help="Mark a task as in-progress"
    )
    in_progress.add_argument("id", type=int)
    in_progress.set_defaults(func=handle_mark_in_progress)

    done = subparsers.add_parser("mark-done", help="Mark a task as done")
    done.add_argument("id", type=int)
    done.set_defaults(func=handle_mark_done)

    list_ = subparsers.add_parser("list", help="List tasks")
    list_.add_argument("status", nargs="?", choices=STATUSES)
    list_.set_defaults(func=handle_list)

    return parser


def main() -> int:
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
