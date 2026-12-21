text = input("Введите произвольный текст: ")
start, end = map(int, input("Введите отрезок (число1 число2): ").split())

print(text[start - 1:end])
