text = input("Введите произвольный текст: ")
str1, str2 = input("Введите две строки через пробел (что_заменить на_что): ").split()

result = text.replace(str1, str2)
print(result)
