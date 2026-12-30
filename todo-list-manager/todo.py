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

if __name__ == "__main__":
    main()