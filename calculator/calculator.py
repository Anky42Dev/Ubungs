import math
from datetime import datetime

from validators import ask_for_number

HISTORY_FILE = "history.txt"


def add(a, b):
    """Возвращает a + b."""
    return a + b

def subtract(a, b):
    """Возвращает a - b."""
    return a - b

def multiply(a, b):
    """Возвращает a * b."""
    return a * b

def divide(a, b):
    """Возвращает a / b, или None если b равно нулю."""
    if b == 0:
        print("Ошибка: деление на ноль невозможно.")
        return None
    return a / b

def power(a, b):
    """Возвращает a в степени b."""
    return a ** b

def modulo(a, b):
    """Возвращает остаток от a / b, или None если b равно нулю."""
    if b == 0:
        print("Ошибка: деление по модулю на ноль.")
        return None
    return a % b

def square_root(a):
    """Возвращает sqrt(a), или None если a отрицательное."""
    if a < 0:
        print("Ошибка: корень из отрицательного числа не определён.")
        return None
    return math.sqrt(a)


def timestamp():
    """Вернуть строку временно́й метки."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def load_history(path):
    """Прочитать прошлые вычисления из файла."""
    try:
        with open(path, "r") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []

def save_history(path, history):
    """Записать все записи истории в файл."""
    with open(path, "w") as f:
        for entry in history:
            f.write(entry + "\n")

def show_history(history):
    """Вывести историю с нумерацией."""
    if len(history) == 0:
        print("Вычислений пока нет.")
        return
    print("История:")
    for i, entry in enumerate(history):
        print(f"  {i + 1}. {entry}")

def record(history, text):
    """Записать вычисление с временно́й меткой."""
    line = f"[{timestamp()}] {text}"
    print(text)
    history.append(line)


def show_help():
    print()
    print("Операции (бинарные): + - * / ^ %")
    print("Операции (унарные):  r (квадратный корень)")
    print("Память: m+ (добавить результат), m- (вычесть), mr (вспомнить), mc (очистить)")
    print("Команды: и (история), о (очистить), ? (помощь), в (выйти)")
    print()


def main():
    print("Простой калькулятор v2.0")
    show_help()

    history = load_history(HISTORY_FILE)
    if len(history) > 0:
        print(f"Загружено {len(history)} прошлых вычислений.")

    memory = 0.0
    last_result = None

    while True:
        operation = input("Операция (? для помощи): ").strip().lower()

        if operation == "в":
            break
        if operation == "?":
            show_help()
            continue
        if operation == "и":
            show_history(history)
            continue
        if operation == "о":
            history.clear()
            print("История очищена.")
            continue

        # Команды памяти
        if operation == "mr":
            print(f"Память: {memory:.2f}")
            continue
        if operation == "mc":
            memory = 0.0
            print("Память очищена.")
            continue
        if operation == "m+":
            if last_result is None:
                print("Пока нет результата для добавления в память.")
            else:
                memory = memory + last_result
                print(f"Память: {memory:.2f}")
            continue
        if operation == "m-":
            if last_result is None:
                print("Пока нет результата для вычитания из памяти.")
            else:
                memory = memory - last_result
                print(f"Память: {memory:.2f}")
            continue

        # Унарные операции
        if operation == "r":
            n = ask_for_number("Число: ")
            result = square_root(n)
            if result is not None:
                text = f"sqrt({n}) = {result:.4f}"
                record(history, text)
                last_result = result
            continue

        # Бинарные операции
        if operation not in ("+", "-", "*", "/", "^", "%"):
            print(f"Неизвестная операция: '{operation}'. Введите ? для помощи.")
            continue

        first = ask_for_number("Первое число: ")
        second = ask_for_number("Второе число: ")

        if operation == "+":
            result = add(first, second)
        elif operation == "-":
            result = subtract(first, second)
        elif operation == "*":
            result = multiply(first, second)
        elif operation == "/":
            result = divide(first, second)
        elif operation == "^":
            result = power(first, second)
        elif operation == "%":
            result = modulo(first, second)

        if result is not None:
            text = f"{first} {operation} {second} = {result:.4f}"
            record(history, text)
            last_result = result

    save_history(HISTORY_FILE, history)
    print(f"История сохранена ({len(history)} записей). До свидания!")


if __name__ == "__main__":
    main()