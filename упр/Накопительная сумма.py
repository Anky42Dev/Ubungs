summ = 0
while True:
    num = input("Введите число и введите 'готово' чтобы узнать итоговую")
    if num == "готово":
        print(f"Итоговая сумма: {summ}")
        break
    summ = summ + int(num)
    print("Текущая сумма: ", summ)