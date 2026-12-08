class BankAccount:
    def __init__(self):
        self.balance = 0
        self.is_open = False

    def get_balance(self):
        if self.is_open:
            return self.balance
        else:
            raise ValueError('account not open')

    def open(self):
        if self.is_open:
            raise ValueError('account already open')
        else:
            self.is_open = True

    def deposit(self, amount):
        if self.is_open:
            if amount > 0:
                self.balance += amount
            else:
                raise ValueError('amount must be greater than 0')
        else:
            raise ValueError('account not open')

    def withdraw(self, amount):
        if self.is_open:
            if amount > self.balance:
                raise ValueError('amount must be less than balance')
            elif amount < 0:
                raise ValueError('amount must be greater than 0')
            else:
                self.balance -= amount
        else:
            raise ValueError('account not open')

    def close(self):
        if self.is_open:
            self.withdraw(self.balance)
            self.is_open = False
        else:
            raise ValueError('account not open')