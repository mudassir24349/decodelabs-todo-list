import json

def add_task(my_tasks):
    task = input("Please enter a task that you want to add: ").strip().lower()

    if task == "":
        print("Task can't be empty.")
    elif task in my_tasks:
        print(f"{task} already exist.")
    else:
        my_tasks.append(task)
        print(f"{task} has been added successfully.")

def view_task(my_task):
    if not my_task:
        print("There isn't any task yet.")
    else:
        print("========== LIST ==========")
        for number, task in enumerate(my_task, start=1):
            print(f"{number}. {task}.")


def delete_task(my_task):
    if not my_task:
        print("There isn't any task. The list is empty.")
        return

    dlt_task = input("Please enter a task that you want to delete: ").strip().lower()
    
    if dlt_task in my_task:
        my_task.remove(dlt_task)
        print(f"{dlt_task} has been successfully deleted.")
    else:
        print(f"{dlt_task} wasn't found.")

def save_task(my_tasks):
    with open("task.json", "w") as file:
        json.dump(my_tasks, file)


def load_task():
    try:
        with open("task.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Task file has been currupted or empty. Please start with an empty list.")
        return []


def main():
    my_tasks = load_task()

    while True:
        print("========== To_Do List ==========")
        print("1. Add Task")
        print("2. View Task")
        print("3. Delete Task")
        print("4. Exit")

        try:
            choice = int(input("Please a choice what you want to do with list: "))
        except ValueError:
            print("Value Error... Please a choice from above list.")
            continue

        if choice == 1:
            add_task(my_tasks)

        elif choice == 2:
            view_task(my_tasks)

        elif choice == 3:
            delete_task(my_tasks)

        elif choice == 4:
            save_task(my_tasks)
            print("\n\n\n========== GOOD BYE ==========\n\n\n")
            break
        else:
            print("Invalid Choice... Please select any choice form list. ")

if __name__ == "__main__":
    main()