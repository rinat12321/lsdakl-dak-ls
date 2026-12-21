def flat_generator(nested_list):
    for sublist in nested_list:
        yield from sublist


row1 = list((1, 2, 3))
row2 = list((4, 5))
row3 = list((6, 7, 8, 9))
matrix = list((row1, row2, row3))

for num in flat_generator(matrix):
    print(num, end=" ")
