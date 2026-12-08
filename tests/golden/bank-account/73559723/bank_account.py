class BankAccount:
    def __init__(self):
        self._open = False

    def get_balance(self):
        if not self._open:
            raise ValueError('account not open')

        return self.balance

    def open(self):
        if self._open:
            raise ValueError('account already open')   
        self._open = True
        self.balance = 0

    def deposit(self, amount):
        if not self._open:
            raise ValueError('account not open')
        elif amount <= 0:
            raise ValueError('amount must be greater than 0')
        else:
            self.balance += amount

    def withdraw(self, amount):
        if not self._open:
            raise ValueError('account not open')
        elif amount <= 0:
            raise ValueError('amount must be greater than 0')
        elif self.balance < amount:
            raise ValueError('amount must be less than balance')
        else:
            self.balance -= amount
        
    def close(self):
        if not self._open:
            raise ValueError('account not open')
        self._open = False
