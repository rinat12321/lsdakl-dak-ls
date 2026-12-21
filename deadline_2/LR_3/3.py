phone_book = {
    "Анна": "+79991112233",
    "Борис": "+79994445566",
    "Виктор": "+79997778899"
}

while True:
    print("\n1 - Показать все контакты")
    print("2 - Добавить контакт")
    print("3 - Удалить контакт")
    print("4 - Выйти")
    
    choice = input("Выберите действие: ").strip()
    
    if choice == "1":
        for name, phone in phone_book.items():
            print(f"{name}: {phone}")
    elif choice == "2":
        name = input("Введите имя: ").strip()
        if name in phone_book:
            print("Контакт с подобным именем уже есть.")
        else:
            phone = input("Введите номер телефона: ").strip()
            phone_book[name] = phone
            print("Контакт добавлен.")
    elif choice == "3":
        name = input("Введите имя для удаления: ").strip()
        if name in phone_book:
            del phone_book[name]
            print("Контакт удален.")
        else:
            print("Такого контакта не существует.")
    elif choice == "4":
        exit()
    else:
        print("Неверный выбор.")
