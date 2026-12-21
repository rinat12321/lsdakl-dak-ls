tasks = []

while True:
    print("\n1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную (удалить)")
    print("4 - Выйти")
    
    choice = input("Выберите действие: ").strip()
    
    if choice == "1":
        if not tasks:
            print("Список задач пуст.")
        else:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
    elif choice == "2":
        task = input("Введите описание задачи: ").strip()
        tasks.append(task)
        print("Задача добавлена.")
    elif choice == "3":
        if not tasks:
            print("Список задач пуст.")
        else:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            idx = int(input("Какую задачу выполнили? ")) - 1
            if 0 <= idx < len(tasks):
                removed = tasks.pop(idx)
                print(f'Задача "{removed}" удалена!')
            else:
                print("Неверный номер задачи.")
    elif choice == "4":
        break
    else:
        print("Неверный выбор.")
