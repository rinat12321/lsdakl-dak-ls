n = int(input("Введите нечетное число n: "))
matrix = [[0] * n for _ in range(n)]

r = n // 2
c = n // 2

# Направления по часовой стрелке: вправо, вниз, влево, вверх
dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]

num = 1
matrix[r][c] = num
step_len = 1
dir_idx = 0

while num < n * n:
    for _ in range(2):
        for _ in range(step_len):
            if num >= n * n:
                break
            r += dr[dir_idx]
            c += dc[dir_idx]
            num += 1
            matrix[r][c] = num
        dir_idx = (dir_idx + 1) % 4
    step_len += 1

width = len(str(n * n))
for row in matrix:
    print(" ".join(f"{val:>{width}}" for val in row))
