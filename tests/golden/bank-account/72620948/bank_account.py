class BankAccount:
    def __init__(self):
        self.balance = 0.0
        self.is_open = False
        pass

    def get_balance(self):
        if not self.is_open:
            raise ValueError("account not open")
        return self.balance

    def open(self):
        if self.is_open:
            raise ValueError("account already open")
        self.is_open = True
        return

    def deposit(self, amount):
        if not self.is_open:
            raise ValueError("account not open")
        if amount < 0:
            raise ValueError("amount must be greater than 0")
        self.balance += amount
        return

    def withdraw(self, amount):
        if not self.is_open:
            raise ValueError("account not open")
        if self.balance < amount:
            raise ValueError("amount must be less than balance")
        if amount < 0:
            raise ValueError("amount must be greater than 0")
        self.balance -= amount
        return

    def close(self):
        if not self.is_open:
            raise ValueError("account not open")
        self.is_open = False
        self.balance = 0.0
        return
