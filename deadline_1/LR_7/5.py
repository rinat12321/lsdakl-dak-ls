import math

expr = input("Введите выражение через пробел (например, 5 + 3): ").split()

num1 = float(expr[0])
op = expr[1]
num2 = float(expr[2])

match op:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/":
        if num2 == 0:
            print("Ошибка: деление на ноль")
        else:
            print(num1 / num2)
    case "%":
        print(num1 % num2)
    case "//":
        print(num1 // num2)
    case "**":
        print(num1 ** num2)
    case "%%":
        print((num1 * num2) / 100)
    case "/**":
        if num1 < 0:
            print("Ошибка: корень из отрицательного числа")
        else:
            print(math.sqrt(num1))
    case _:
        print("Неизвестный оператор")
