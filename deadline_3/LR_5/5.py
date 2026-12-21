class Task:
    def __init__(self, description: str, priority: int) -> None:
        self.description = description
        self.priority = priority


class TaskManager:
    def __init__(self) -> None:
        self.tasks: list[Task] = []

    def add_task(self, description: str, priority: int) -> None:
        self.tasks.append(Task(description, priority))

    def show_tasks(self) -> None:
        for task in self.tasks:
            print(f"{task.description} - {task.priority}")


manager = TaskManager()
manager.add_task("Купить хлеб", 1)
manager.add_task("Сделать домашку", 10)
manager.show_tasks()
