menu = []
while True:
    new = input("Введите новый эл меню и введите готово если все: ")
    if new == "готово":
        for i in menu:
            print(i)
        break
    menu.append(new)
