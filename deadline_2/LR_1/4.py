from random import randint

random_num = randint(1, 100)

while True:
    guess = int(input("Угадайте число: "))
    if guess > random_num:
        print("Меньше")
    elif guess < random_num:
        print("Больше")
    else:
        print("Угадал!")
        break
