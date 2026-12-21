symbol = input("Символ: ")
height = int(input("Высота: "))
width = int(input("Ширина: "))

row = 0
while row < height:
    col = 0
    while col < width:
        print(symbol, end="")
        col += 1
    print()
    row += 1
