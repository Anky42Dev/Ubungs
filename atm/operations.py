def show_balance(account):
    print(f"Текущий баланс: {account['balance']:.2f} руб.")

def deposit(account, amount):
    if amount <= 0:
        print("Сумма пополнения должна быть положительной.")
        return
    account["balance"] = account["balance"] + amount
    print(f"Пополнено на {amount:.2f} руб.")

def withdraw(account, amount):
    if amount <= 0:
        print("Сумма снятия должна быть положительной.")
        return
    if amount > account["balance"]:
        print("Недостаточно средств.")
        return
    account["balance"] = account["balance"] - amount
    print(f"Снято {amount:.2f} руб.")