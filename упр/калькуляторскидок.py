summ = int(input("Введите сумму покупки: "))
have_kupon = input("Есть ли у вас купон? (да/нет): ") == "да"

if summ >= 1000 and have_kupon:
    print(f"Итоговая цена со скидкой 15%: {summ * 0.85}")

elif summ >= 1000:
    print(f"Итоговая цена со скидкой 10%: {summ * 0.90}")

else:
    print(f"Итоговая цена: {summ}")