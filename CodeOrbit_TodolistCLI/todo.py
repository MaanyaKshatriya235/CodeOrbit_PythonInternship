"""CodeOrbit Tech - Task 2: To-Do List CLI App"""

FILENAME = "tasks.txt"


def load_tasks():
    """Load tasks from the text file (if it exists) into a list."""
    try:
        with open(FILENAME, "r") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    """Save the current task list to the text file."""
    with open(FILENAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")


def add_task(tasks):
    """Add a new task to the list."""
    task = input("Enter the task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print(f"Added: '{task}'")
    else:
        print("Task cannot be empty.")


def view_tasks(tasks):
    """Display tasks as a numbered list."""
    if not tasks:
        print("\nYour to-do list is empty.")
        return
    print("\n----- YOUR TASKS -----")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print("----------------------")


def remove_task(tasks):
    """Remove a task by its number."""
    if not tasks:
        print("Nothing to remove.")
        return
    view_tasks(tasks)
    try:
        number = int(input("Enter the task number to remove: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks(tasks)
            print(f"Removed: '{removed}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def show_menu():
    print("\n===== TO-DO LIST =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")


def main():
    tasks = load_tasks()
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1-4.")


if __name__ == "__main__":
    main()
