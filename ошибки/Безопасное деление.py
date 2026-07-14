while True:
    try:
        first = float(input("Введите первое число: "))
        sec = float(input("Введите второе число: "))
        print(first / sec)
        break

    except ValueError:
        print("Это не число. Попробуйте ещё.")

    except ZeroDivisionError:
        print("На ноль делить нельзя.")