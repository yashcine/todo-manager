
# To-Do Manager

## About the Project
This is a simple To-Do Manager program made using Python.
It helps users manage their daily tasks through a menu.
The tasks are saved in a JSON file, so they will not
disappear when the program is closed.

## Features
- Add a new task.
- View all tasks.
- Mark a task as completed.
- Delete a task.
- Set a due date for tasks.
- Save tasks in a JSON file.
- Check invalid dates and task IDs.

## Available Options

1. Add Task - Enter a task name and due date.
2. List Tasks - View all saved tasks.
3. Mark as Done - Change a task's status to completed.
4. Delete Task - Remove a task using its ID.
5. Quit - Exit the program.

## Files Used
- todo_manager.py - Contains the Python code.
- tasks.json - Stores the task details.
- README.md - Contains project information.

## How to Run
1. Install Python.
2. Open the project folder.
3. Run the program using:

python todo_manager.py

## Example
A user can add a task like "Study Python"
with a due date of 2026-12-25.

The task will be saved in tasks.json.
When the program is opened again, the saved
task can still be viewed.

## Storage
The program automatically saves changes
to the JSON file whenever a task is added,
completed or deleted.
