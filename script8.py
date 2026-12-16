products = [
    {"name": "Чипсы Lay's (Хрумки)", "price": 150, "count": 10},
    {"name": "Сухарики Кириешки (Хрумки)", "price": 60, "count": 15},
    {"name": "Добрый Кола (Газява)", "price": 130, "count": 12},
    {"name": "Лимонад Байкал (Газява)", "price": 110, "count": 10}
]

print("добро пожаловать")
bag_choice = input("Выберите пакет 1 - маленький 10р 2 - большой 20р 3 - не надо\n")

if bag_choice == "2":
    bag = "большой пакет"
    total = 20
else:
    bag = "маленький пакет"
    total = 10

cart = []

while True:

    print("Корзина:", cart)
    print("итого:", total, "руб")


    action = input("1 - Взять товар   2 - Убрать товар   3 - На кассу   0 - Выход: ")

    if action == "0":
        print("Вы ушли из магазина.")
        break

    elif action == "1":
        print("\nПолки магазина:")
        for i in range(len(products)):
            print(i + 1, "-", products[i]["name"], products[i]["price"], "руб. (осталось:", products[i]["count"], ")")

        index = int(input("Введите номер товара: ")) - 1
        if 0 <= index < len(products) and products[index]["count"] > 0:

            total = total + products[index]["price"]
            products[index]["count"] = products[index]["count"] - 1
            print("Добавлено:", products[index]["name"])
        else:
            print("Такого товара нет или он закончился.")

    elif action == "2":
        if len(cart) == 0:
            print("Корзина пуста.")
        else:
            index = int(input("какой по счету товар убрать из корзины? ")) - 1
            if 0 <= index < len(cart):



    elif action == "3":
        customer_name = input("Введите ваше имя: ")

        print("Покупатель:", customer_name)
        print("Пакет:", bag)
        print("Товары:", cart)
        print("итого", total, "руб")
        break