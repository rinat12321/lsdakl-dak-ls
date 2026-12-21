password = input("Придумайте пароль: ")
confirm = input("Подтвердите пароль: ")

if password != confirm:
    print("Пароли не совпадают!")
else:
    login_pass = input("Введите пароль для входа: ")
    if login_pass == password:
        print("Access")
    else:
        print("Denied")
