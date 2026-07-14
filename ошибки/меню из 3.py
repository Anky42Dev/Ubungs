from math import expm1

menu = [1, 2, 3]
while True:
    print(menu)
    try:
        op = int(input('Выберите что то из меню: '))
        if op in menu:
            print("...")
            break
        else:
            print("Введите только то что в меню: ")
            continue

    except ValueError:
        print("В меню только числа: ")
