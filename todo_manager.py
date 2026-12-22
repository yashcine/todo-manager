
import json
import os
from datetime import datetime
FILE_NAME = "tasks.json"
def load_tasks():
    if not os.path.exists(FILE_NAME):
        print("Warning: Tasks file not found. Starting with an empty list.")
        return []
    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)
            if not isinstance(tasks, list):
                raise ValueError("Invalid task data")
            return tasks
    except (json.JSONDecodeError, ValueError, OSError):
        print("Warning: Tasks file is missing or damaged. Starting with an empty list.")
        return []
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)
def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    due_date = input("Enter due date (YYYY-MM-DD) or leave blank: ").strip()
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date! Use YYYY-MM-DD.")
            return
    new_id = max((task["id"] for task in tasks), default=0) + 1
    task = {
        "id": new_id,
        "title": title,
        "due_date": due_date,
        "done": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")
def list_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    sorted_tasks = sorted(
        tasks,
        key=lambda task: (
            task["done"],
            task["due_date"] or "9999-12-31"
        )
    )
    print("\n--- Your Tasks ---")
    for task in sorted_tasks:
        status = "Done" if task["done"] else "Pending"
        date = task["due_date"] or "No due date"
        print(f'{task["id"]}. {task["title"]} | {date} | {status}')
def mark_done(tasks):
    try:
        task_id = int(input("Enter task ID to complete: "))
    except ValueError:
        print("Please enter a valid ID.")
        return
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Task marked as done!")
            return
    print("Task ID not found.")
def delete_task(tasks):
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Please enter a valid ID.")
        return
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return
    print("Task ID not found.")
def main():
    tasks = load_tasks()
    while True:
        print("\n===== TO-DO MANAGER =====")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Quit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
