from random import randint

counter = {
    "Яблоки": {"max": 20, "current": 10},
    "Бананы": {"max": 15, "current": 8},
    "Арбузы": {"max": 10, "current": 5}
}

store = {
    "Яблоки": {"max": 50, "current": 20},
    "Бананы": {"max": 40, "current": 15},
    "Арбузы": {"max": 30, "current": 10}
}

price = {
    "Яблоки": {"sale_price": 50, "purchase price": 25},
    "Бананы": {"sale_price": 70, "purchase price": 35},
    "Арбузы": {"sale_price": 200, "purchase price": 100}
}

money = 1000
day = 1

print("=== CRM система Ларька Рината ===")

while day <= 10:
    print(f"\n--- ДЕНЬ {day} | Баланс: {money} руб. ---")
    daily_income = 0
    
    # Колебание цен в начале дня
    for fruit in price:
        price[fruit]["sale_price"] = max(10, price[fruit]["sale_price"] + randint(-10, 15))
        price[fruit]["purchase price"] = max(5, price[fruit]["purchase price"] + randint(-5, 10))
    
    while True:
        print("\nПрилавок:", {k: f"{v['current']}/{v['max']}" for k, v in counter.items()})
        print("Склад (за прилавком):", {k: f"{v['current']}/{v['max']}" for k, v in store.items()})
        print("Цены (продажа/закупка):", {k: f"{v['sale_price']}/{v['purchase price']}" for k, v in price.items()})
        
        print("\nДействия: 1 - Переложить на прилавок | 2 - Закупить на склад | 3 - Торговать (завершить день)")
        cmd = input("Выбор: ").strip()
        
        if cmd == "1":
            fruit = input("Какой фрукт переложить? (Яблоки/Бананы/Арбузы): ").capitalize()
            if fruit in counter:
                qty = int(input("Сколько штук?: "))
                space = counter[fruit]["max"] - counter[fruit]["current"]
                actual = min(qty, store[fruit]["current"], space)
                store[fruit]["current"] -= actual
                counter[fruit]["current"] += actual
                print(f"Переложено {actual} шт.")
        elif cmd == "2":
            fruit = input("Какой фрукт закупить? (Яблоки/Бананы/Арбузы): ").capitalize()
            if fruit in store:
                qty = int(input("Сколько штук?: "))
                space = store[fruit]["max"] - store[fruit]["current"]
                actual = min(qty, space)
                cost = actual * price[fruit]["purchase price"]
                if money >= cost:
                    money -= cost
                    store[fruit]["current"] += actual
                    print(f"Закуплено {actual} шт. за {cost} руб.")
                else:
                    print("Недостаточно денег!")
        elif cmd == "3":
            # Симуляция продаж за день
            for fruit in counter:
                if counter[fruit]["current"] > 0:
                    sold = randint(0, counter[fruit]["current"])
                    counter[fruit]["current"] -= sold
                    earned = sold * price[fruit]["sale_price"]
                    daily_income += earned
                    print(f"Продано {fruit}: {sold} шт. (+{earned} руб.)")
            
            # Набег Ашота (шанс 20%)
            if randint(1, 100) <= 20:
                target = list(counter.keys())[randint(0, len(counter) - 1)]
                if counter[target]["current"] > 0:
                    percent = randint(50, 100) / 100
                    stolen = int(counter[target]["current"] * percent)
                    counter[target]["current"] -= stolen
                    print(f"ТРЕВОГА! Ашот Похититель Арбузов украл {stolen} шт. ({target}) с прилавка!")
            
            money += daily_income
            print(f"Итог дня {day}: заработано {daily_income} руб. Общий баланс: {money} руб.")
            break
    
    if money <= 0:
        print("\nДеньги закончились! Пришлось закрыть бизнес и уехать обратно на арбузные плантации.")
        break
        
    day += 1

if day > 10 and money > 0:
    print("\nПОБЕДА! Вы продержались 10 дней, полиция поймала Ашота, а ваш бизнес процветает!")
