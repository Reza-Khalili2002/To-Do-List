import csv
import os


class Task:
    def __init__(self, title, description, priority):
        self.title = title
        self.description = description
        self.priority = priority

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority
        }


class ToDoList:
    def __init__(self, filename="tasks.csv"):
        self.filename = filename
        self.tasks = []
        self.load_from_csv()

    def add_task(self, task):
        self.tasks.append(task)
        self.save_to_csv()

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            self.save_to_csv()
            print("Task successfully deleted.")
        else:
            print("The task number is invalid.")

    def show_tasks(self):
        if not self.tasks:
            print("The task list is empty.")
            return

        for i, task in enumerate(self.tasks):
            print(f"""
{i + 1}. {task.title}
   ِِDescription: {task.description}
   Priority: {task.priority}
""")

    def save_to_csv(self):
        with open(self.filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["title", "description", "priority"]
            )
            writer.writeheader()
            for task in self.tasks:
                writer.writerow(task.to_dict())

    def load_from_csv(self):
        if not os.path.exists(self.filename):
            return

        with open(self.filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                task = Task(
                    row["title"],
                    row["description"],
                    row["priority"]
                )
                self.tasks.append(task)


def show_menu():
    print("""
To-do list management
1. Add a new task
2. Delete task
3. Show tasks
4. Exit
""")


def main():
    todo_list = ToDoList()

    while True:
        show_menu()
        choice = input("Enter your Choice: ")

        if choice == "1":
            title = input("Task title: ")
            description = input("Description: ")
            priority = input("Priority (High/Medium/Low): ")
            task = Task(title, description, priority)
            todo_list.add_task(task)
            print("New task added.")

        elif choice == "2":
            todo_list.show_tasks()
            index = int(input("Task number to delete: ")) - 1
            todo_list.remove_task(index)

        elif choice == "3":
            todo_list.show_tasks()

        elif choice == "4":
            print("Exited the program.")
            break

        else:
            print("Invalid selection!")


if __name__ == "__main__":
    main()
