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

if __name__ == "__main__":
    main()