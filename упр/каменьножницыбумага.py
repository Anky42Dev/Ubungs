first = input("Что выбрал игрок 1? (камень/ножницы/бумага): ")
second = input("Что выбрал игрок 2? (камень/ножницы/бумага): ")

if first not in ["камень", "ножницы", "бумага"] or second not in ["камень", "ножницы", "бумага"]:
    print("Некорректный ввод")
elif first == second:
    print("Ничья")
elif first == "камень" and second == "ножницы":
    print("Игрок 1 победил")
elif first == "бумага" and second == "камень":
    print("Игрок 1 победил")
elif first == "ножницы" and second == "бумага":
    print("Игрок 1 победил")
else:
    print("Игрок 2 победил")