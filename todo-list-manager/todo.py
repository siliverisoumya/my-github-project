tasks = []

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added successfully!")

def main():
    print("===== TO-DO LIST MANAGER =====")
    add_task()

if __name__ == "__main__":
    main()