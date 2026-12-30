tasks = [
    {"name": "Study Python", "completed": False},
    {"name": "Complete Git practical", "completed": False}
]

def view_tasks():
    for i, task in enumerate(tasks, 1):
        status = "Completed" if task["completed"] else "Pending"
        print(i, task["name"], "-", status)

def complete_task():
    view_tasks()
    try:
        number = int(input("Enter task number to complete: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task completed successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Enter a valid number.")

def delete_task():
    view_tasks()
    try:
        number = int(input("Enter task number to delete: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print("Deleted:", removed["name"])
        else:
            print("Invalid task number.")
    except ValueError:
        print("Enter a valid number.")

def main():
    print("===== TO-DO LIST MANAGER =====")
    print("1. View tasks")
    print("2. Complete task")
    print("3. Delete task")

    choice = input("Enter your choice: ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        complete_task()
    elif choice == "3":
        delete_task()
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()