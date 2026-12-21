class BankAccount:
    def __init__(self, account_holder: str, balance: float = 0) -> None:
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount: float) -> None:
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            print("Недостаточно средств!")
        else:
            self.balance -= amount

    def get_balance(self) -> float:
        return self.balance


account = BankAccount("Ivanov", 100)
account.deposit(50)
account.withdraw(200)
account.withdraw(30)
print(account.get_balance())
