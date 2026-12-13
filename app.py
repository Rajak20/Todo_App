
import json
import os

FILE_NAME = "tasks.json"


# Load tasks from JSON file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Error: Task file is corrupted.")
            return []
        except OSError as e:
            print("Error loading tasks:", e)
            return []
    return []


# Save tasks into JSON file
def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(tasks, file, indent=4)
    except OSError as e:
        print("Error saving tasks:", e)


# Add a new task
def add_task(tasks):
    print("\n--- Add New Task ---")

    name = input("Enter task name: ").strip()
    description = input("Enter task description: ").strip()

    if not name:
        print("Task name cannot be empty!")
        return

    new_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": new_id,
        "name": name,
        "description": description,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


# View all tasks
def view_tasks(tasks):
    print("\n--- All Tasks ---")

    if not tasks:
        print("No tasks available.")
        return

    for task in tasks:
        print("-" * 40)
        print(f"ID          : {task['id']}")
        print(f"Name        : {task['name']}")
        print(f"Description : {task['description']}")
        print(f"Status      : {task['status']}")

    print("-" * 40)


# Update an existing task
def update_task(tasks):
    print("\n--- Update Task ---")

    if not tasks:
        print("No tasks available to update.")
        return

    try:
        task_id = int(input("Enter task ID to update: "))

        for task in tasks:
            if task["id"] == task_id:

                print("1. Update Task Name")
                print("2. Update Description")
                print("3. Update Both")

                choice = input("Enter your choice: ")

                if choice == "1":
                    name = input("Enter new task name: ").strip()
                    if name:
                        task["name"] = name
                    else:
                        print("Task name cannot be empty!")
                        return

                elif choice == "2":
                    task["description"] = input(
                        "Enter new description: "
                    ).strip()

                elif choice == "3":
                    name = input("Enter new task name: ").strip()
                    if not name:
                        print("Task name cannot be empty!")
                        return

                    description = input(
                        "Enter new description: "
                    ).strip()

                    task["name"] = name
                    task["description"] = description

                else:
                    print("Invalid choice!")
                    return

                save_tasks(tasks)
                print("Task updated successfully!")
                return

        print("Task ID not found.")

    except ValueError:
        print("Please enter a valid numeric ID.")


# Delete a task
def delete_task(tasks):
    print("\n--- Delete Task ---")

    try:
        task_id = int(input("Enter task ID to delete: "))

        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                save_tasks(tasks)
                print("Task deleted successfully!")
                return

        print("Task ID not found.")

    except ValueError:
        print("Please enter a valid numeric ID.")


# Change task status
def update_status(tasks):
    print("\n--- Update Task Status ---")

    try:
        task_id = int(input("Enter task ID: "))

        for task in tasks:
            if task["id"] == task_id:

                print("1. Pending")
                print("2. Completed")

                choice = input("Select status: ")

                if choice == "1":
                    task["status"] = "Pending"

                elif choice == "2":
                    task["status"] = "Completed"

                else:
                    print("Invalid status choice!")
                    return

                save_tasks(tasks)
                print("Task status updated successfully!")
                return

        print("Task ID not found.")

    except ValueError:
        print("Please enter a valid numeric ID.")


# Search tasks by name
def search_task(tasks):
    print("\n--- Search Task ---")

    keyword = input("Enter task name to search: ").strip().lower()

    if not keyword:
        print("Search keyword cannot be empty!")
        return

    found = False

    for task in tasks:
        if keyword in task["name"].lower():
            print("-" * 40)
            print(f"ID          : {task['id']}")
            print(f"Name        : {task['name']}")
            print(f"Description : {task['description']}")
            print(f"Status      : {task['status']}")
            found = True

    if not found:
        print("No matching tasks found.")


# Main application
def main():

    tasks = load_tasks()

    while True:

        print("\n========== TODO APPLICATION ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Update Task Status")
        print("6. Search Task")
        print("7. Exit")
        print("======================================")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            update_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            update_status(tasks)

        elif choice == "6":
            search_task(tasks)

        elif choice == "7":
            print("Thank you for using TODO Application!")
            break

        else:
            print("Invalid choice! Please select between 1 and 7.")


if __name__ == "__main__":
    main()
