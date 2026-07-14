inventory = {"яблоко": 10, "банан": 5, "вишня": 8}
while True:
    tovar = input("Введите товар или 'готово': ")
    if tovar == "готово":
        print(inventory)
        break
    kol = int(input("Введите количество: "))
    if tovar in inventory:
        inventory[tovar] += kol
        print(f"Товар {tovar} пополнен на: {inventory[tovar]}")
    else:
        inventory[tovar] = kol
        print(f"Был добавлен товар {tovar} в колие: {inventory[tovar]} ")
