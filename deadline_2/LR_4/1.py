grades = []

grades.append(5)
grades.append(4)
grades.append(3)
grades.append(5)
grades.append(2)

print(f"Текущие оценки: {grades}")

grades.pop(0)
grades.pop(-1)

avg_grade = sum(grades) / len(grades)
print(f"Средний балл: {avg_grade}")
print(f"Итоговые оценки: {grades}")
