try:
    age = int(input("Введите ваш возаст: "))
    print(f"Вы ввели {age}.")
except ValueError:
    print("Это не число.")