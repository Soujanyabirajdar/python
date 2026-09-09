tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            status = "✔️" if task["done"] else "❌"
            print(f"{i}. {task['title']} [{status}]")

def add_task(title):
    tasks.append({"title": title, "done": False})

def mark_done(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True

def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

def menu():
    while True:
        print("\n--- To‑Do App ---")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            title = input("Enter task: ")
            add_task(title)
        elif choice == "3":
            show_tasks()
            idx = int(input("Enter task number to mark done: ")) - 1
            mark_done(idx)
        elif choice == "4":
            show_tasks()
            idx = int(input("Enter task number to delete: ")) - 1
            delete_task(idx)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
