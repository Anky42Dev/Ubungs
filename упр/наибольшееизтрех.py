a = int(input("Введите 1 число: "))
b = int(input("Введите 2 число: "))
c = int(input("Введите 2 число: "))

if a >= b and a >= c:
    print(f"1 число {a} наибольшее среди трех")
elif b >= a and b >= c:
    print(f"2 число {b} наибольшее")
else:
    print(f"3 число {c} наибольшее")

