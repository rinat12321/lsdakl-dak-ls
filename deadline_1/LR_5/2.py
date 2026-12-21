a, b, c = map(int, input("Введите 3 целых числа через пробел: ").split())

# Пункт 2-3
mul_ab = a * b
mul_bc = b * c
mul_ca = c * a

# Пункт 4-5
pow_a = a ** 4
mod_bc = b % c
div_ca = c // a

# Пункт 6
print(f"{a} * {b} = {mul_ab}")
print(f"{b} * {c} = {mul_bc}")
print(f"{c} * {a} = {mul_ca}")
print(f"{a} ** 4 = {pow_a}")
print(f"{b} % {c} = {mod_bc}")
print(f"{c} // {a} = {div_ca}")
print("Сумма результатов пункта 4 =", pow_a + mod_bc + div_ca)
