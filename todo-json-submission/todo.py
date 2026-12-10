"""Command-line to-do list stored in tasks.json.

Usage:
    python todo.py list
    python todo.py add Water the sample plants
    python todo.py done 2
"""
import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def print_usage():
    print("Commands:")
    print("  list            show every task")
    print("  add <title>     add a new task")
    print("  done <number>   mark a task as finished")


def load_tasks():
    """Load tasks from JSON, or start with an empty list if the file is absent."""
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as file:
        tasks = json.load(file)
    if not isinstance(tasks, list):
        raise ValueError("tasks.json must contain a JSON list of tasks.")
    return tasks


def save_tasks(tasks):
    """Persist all tasks to the JSON file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)
        file.write("\n")


def main(args):
    try:
        tasks = load_tasks()
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Could not load tasks.json: {error}")
        return

    if not args:
        print_usage()
        return

    command = args[0].lower()

    if command == "list":
        if not tasks:
            print("Your to-do list is empty.")
            return
        for number, task in enumerate(tasks, start=1):
            marker = "x" if task.get("done", False) else " "
            print(f"{number}. [{marker}] {task.get('title', '')}")

    elif command == "add":
        title = " ".join(args[1:]).strip()
        if not title:
            print("Please provide a task title. Example: python todo.py add Buy groceries")
            return
        tasks.append({"title": title, "done": False})
        save_tasks(tasks)
        print(f"Added task: {title}")

    elif command == "done":
        if len(args) < 2:
            print("Please provide a task number, for example: python todo.py done 1")
            return
        try:
            number = int(args[1])
        except ValueError:
            print(f"'{args[1]}' is not a valid task number. Please use a number.")
            return
        if number < 1 or number > len(tasks):
            print(f"Task number must be between 1 and {len(tasks)}.")
            return
        task = tasks[number - 1]
        if task.get("done", False):
            print(f"Task {number} is already completed: {task.get('title', '')}")
            return
        task["done"] = True
        save_tasks(tasks)
        print(f"Completed task {number}: {task.get('title', '')}")

    else:
        print(f"Unknown command: {command}")
        print_usage()


if __name__ == "__main__":
    main(sys.argv[1:])
