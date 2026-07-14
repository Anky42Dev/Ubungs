sec = 7
while True:
    n = int(input("Введите ваше предположение: "))
    if n == sec:
        print("Вы угадали!")
        break
    elif n > sec:
        print("Слишком много")
        continue
    else:
        print("Слишком мало")
        continue
