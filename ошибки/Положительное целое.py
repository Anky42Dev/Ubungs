def ask_for_positive_int(prompt):
    while True:
        try:
            num = int(input(prompt))
            if num <= 0:
                print("Введите положительное число.")
                continue
            return num

        except ValueError:
            print("Это не число")

num = ask_for_positive_int("Введите число: ")
print(num)