# todo.py

import os

FILENAME = "tasks.txt"

def load_tasks():
    tasks = []
    if os.path.exists(FILENAME):
        with open(FILENAME, 'r') as f:
            for line in f:
                task, done = line.strip().split('|')
                tasks.append({'task': task, 'done': done == 'True'})
    return tasks

def save_tasks(tasks):
    with open(FILENAME, 'w') as f:
        for t in tasks:
            f.write(f"{t['task']}|{t['done']}\n")

def add_task(tasks):
    task = input("Enter a new task: ")
    tasks.append({'task': task, 'done': False})
    print("Task added.")

def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    for i, t in enumerate(tasks, 1):
        status = "✅" if t['done'] else "❌"
        print(f"{i}. {t['task']} [{status}]")

def mark_task_done(tasks):
    view_tasks(tasks)
    num = int(input("Enter task number to mark as done: "))
    if 0 < num <= len(tasks):
        tasks[num - 1]['done'] = True
        print("Task marked as done.")

def delete_task(tasks):
    view_tasks(tasks)
    num = int(input("Enter task number to delete: "))
    if 0 < num <= len(tasks):
        tasks.pop(num - 1)
        print("Task deleted.")

def main():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do Menu ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Save and Exit")
        5
        

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            mark_task_done(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print("Tasks saved. Bye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
