import json
from pathlib import Path

TASKS_FILE = Path("tasks.json")
tasks = []


def load_tasks():
    global tasks

    if TASKS_FILE.exists():
        try:
            with TASKS_FILE.open("r", encoding="utf-8") as file:
                tasks = json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not load saved tasks. Starting with an empty list.")
            tasks = []


def save_tasks():
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def add_task():
    task = input("Enter task: ")
    tasks.append({"task": task, "completed": False})
    save_tasks()
    print("Task added successfully!")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Pending"
        print(f"{i}. {task['task']} - {status}")


def mark_completed():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to mark as completed: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            save_tasks()
            print("Task deleted successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

def search_task():
    if not tasks:
        print("No tasks available.")
        return

    keyword = input("Enter task name to search: ").strip().lower()

    if not keyword:
        print("Please enter a search keyword.")
        return

    found = False

    for i, task in enumerate(tasks, start=1):
        if keyword in task["task"].lower():
            status = "Done" if task["completed"] else "Pending"
            print(f"{i}. {task['task']} - {status}")
            found = True

    if not found:
        print("No matching tasks found.")

def main():
    load_tasks()

    while True:
        print("\n--- TO-DO LIST MANAGER ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Search Task")
        print("6.Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_completed()
        elif choice == "4":
            delete_task()
        elif choice == "5":
             search_task()
        elif choice == "6":
             print("Exiting application.")
             break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
