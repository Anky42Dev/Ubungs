from validators import ask_for_number
from data import STARTING_ACCOUNTS
from operations import show_balance, deposit, withdraw


def run_session(account):
    """Запустить один сеанс меню."""
    while True:
        print()
        print("1. Показать баланс")
        print("2. Пополнить")
        print("3. Снять")
        print("4. Выйти из аккаунта")
        choice = input("Выберите действие: ")

        if choice == "1":
            show_balance(account)
        elif choice == "2":
            amount = ask_for_number("Сколько пополнить? ")
            deposit(account, amount)
        elif choice == "3":
            amount = ask_for_number("Сколько снять? ")
            withdraw(account, amount)
        elif choice == "4":
            print("Выход из аккаунта.")
            return
        else:
            print(f"Неизвестный выбор: '{choice}'.")


def main():
    accounts = {
        card: dict(info) for card, info in STARTING_ACCOUNTS.items()
    }
    print("Добро пожаловать в Банкомат.")

    while True:
        print()
        card = input("Введите номер карты (или 'выйти'): ")
        if card == "выйти":
            break
        if card not in accounts:
            print("Неизвестный номер карты.")
            continue

        account = accounts[card]
        print(f"Здравствуйте, {account['name']}.")
        run_session(account)

    print("\nДо свидания!")


if __name__ == "__main__":
    main()