<<<<<<< HEAD
tasks = [
    {"name": "Study Python", "completed": False},
    {"name": "Complete Git practical", "completed": False}
]

def complete_task():
    for i, task in enumerate(tasks, 1):
        print(i, task["name"], "-", "Completed" if task["completed"] else "Pending")

    number = int(input("Enter task number to complete: "))

    if 1 <= number <= len(tasks):
        tasks[number - 1]["completed"] = True
        print("Task completed successfully!")
    else:
        print("Invalid task number.")

def main():
    print("===== TO-DO LIST MANAGER =====")
    complete_task()
=======
tasks = ["Study Python", "Complete Git practical"]

def delete_task():
    view_tasks()
    try:
        number = int(input("Enter task number to delete: "))
        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def view_tasks():
    for i, task in enumerate(tasks, 1):
        print(i, task)

def main():
    print("===== TO-DO LIST MANAGER =====")
    delete_task()
>>>>>>> c6af4c4860929011fb202d374ebc9e5df24cf23e

if __name__ == "__main__":
    main()