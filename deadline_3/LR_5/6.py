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

    def get_high_priority_tasks(self, min_priority: int) -> list[Task]:
        return [task for task in self.tasks if task.priority >= min_priority]


manager = TaskManager()
manager.add_task("Купить хлеб", 1)
manager.add_task("Сделать домашку", 10)
manager.add_task("Подготовиться к зачету", 7)

important = manager.get_high_priority_tasks(5)
for task in important:
    print(task.description)
