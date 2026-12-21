import random

field = [[' ', ' ', ' '],
         [' ', ' ', ' '],
         [' ', ' ', ' ']]

def print_board():
    print("   0  1  2")
    for i, row in enumerate(field):
        display_row = [cell if cell != ' ' else '_' for cell in row]
        print(f"{i}  " + "  ".join(display_row))

def check_win(player):
    for i in range(3):
        if all(field[i][j] == player for j in range(3)) or all(field[j][i] == player for j in range(3)):
            return True
    if (field[0][0] == field[1][1] == field[2][2] == player) or (field[0][2] == field[1][1] == field[2][0] == player):
        return True
    return False

def is_draw():
    return all(cell != ' ' for row in field for cell in row)

mode = input("Выберите режим (1 - два игрока, 2 - против компьютера): ").strip()
current_player = 'X'

while True:
    print_board()
    if mode == "2" and current_player == 'O':
        empty_cells = [(r, c) for r in range(3) for c in range(3) if field[r][c] == ' ']
        r, c = random.choice(empty_cells)
        print(f"Ход компьютера O: {r},{c}")
    else:
        try:
            coords = input(f"Ход игрока {current_player} (строка,столбец): ").replace(" ", "").split(",")
            r, c = int(coords[0]), int(coords[1])
            if not (0 <= r <= 2 and 0 <= c <= 2):
                print("Координаты должны быть от 0 до 2!")
                continue
            if field[r][c] != ' ':
                print("Эта клетка уже занята!")
                continue
        except (ValueError, IndexError):
            print("Введите координаты в формате: 1,1")
            continue

    field[r][c] = current_player

    if check_win(current_player):
        print_board()
        print(f"Победил игрок {current_player}!")
        break
    if is_draw():
        print_board()
        print("Ничья!")
        break

    current_player = 'O' if current_player == 'X' else 'X'
