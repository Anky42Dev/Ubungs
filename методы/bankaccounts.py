class BankAccount:
    total_accounts = 0

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        self.balance += amount

    @classmethod
    def total_opened(cls):
        return cls.total_accounts


    @staticmethod
    def is_valid_amount(amount):
        return isinstance(amount, (int, float)) and amount > 0


acc1 = BankAccount('Ирина', 1000)
acc2 = BankAccount('Олег', 500)

acc1.deposit(200)
print(acc1.balance)
print(acc2.balance)
print(BankAccount.total_opened())
print(BankAccount.is_valid_amount(-50))