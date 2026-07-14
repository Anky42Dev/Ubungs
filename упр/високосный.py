year = int(input("Введите год: "))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print(f"Год {year} яыляется високосным")
else:
    print(f"Год {year} не яыляется високосным")
