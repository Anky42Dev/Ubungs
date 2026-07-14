summ = 0

while True:
    num = input("Введите число или напишите 'готово': ")

    if num == "готово":
        print(f"Вся сумма: {summ}")
        break

    summ += int(num)
    print(f"Текущая сумма: {summ}")