# greets = {
#     "русский": "Привет",
#     "английский": "Hello",
#     "японский": "Konnichiwa"
# }
#
# yours = input("Введите язык: ")
#
# if yours in greets:
#     print(greets[yours])
# else:
#     print("Извините, я не знаю этот язык.")


# players = {
#     "Саша": 67,
#     "Андрей": 78,
#     "Катя": 99,
#     "Милана": 89,
# }
# for name, capital in players.items():
#     print(f"{name}: {capital}")
#

# pred = input("Введите предложение: ")
# slova = pred.split()
#
# dick = {}
#
# for i in slova:
#     if i in dick:
#         dick[i] += 1
#     else:
#         dick[i] = 1
#
# print(dick)

# dick = {}
# while True:
#     tovars = input("Введите товар или готово чтобы выйти")
#     if tovars == "готово":
#         total = 0
#         for i in dick.values():
#             total += i
#         print(f"Вот итоговая цена: {total}")
#         break
#     else:
#         prices = int(input("Введите цену "))
#         dick[tovars] = prices
# print(dick)



tel = {}

print("Добро пожаловать в телефонную книгу!")

def add_num(name, num):
    tel[name] = num
    print("Запись добавлена.")

def find_num(name):
    if name in tel:
        return tel[name]
    else:
        return "Такого имени нет в книге."

def delete_num(name):
    if name in tel:
        del tel[name]
        return "Запись удалена."
    else:
        return "Такого имени нет в книге."

while True:
    de = input(
        "\nЧто хотите сделать?\n"
        "1) добавить\n"
        "2) найти\n"
        "3) удалить\n"
        "4) выйти\n"
        "Введите действие: "
    )

    if de == "выйти":
        print("До свидания!")
        break

    elif de == "добавить":
        name = input("Введите имя: ")
        num = input("Введите номер: ")
        add_num(name, num)

    elif de == "найти":
        name = input("Введите имя: ")
        print(find_num(name))

    elif de == "удалить":
        name = input("Введите имя: ")
        print(delete_num(name))

    else:
        print("Такого действия нет.")