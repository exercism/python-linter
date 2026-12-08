import threading

class BankAccount:
    def __init__(self):
        self._open = False
        self._mutex = threading.Lock()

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
            with self._mutex:
                self.balance += amount

    def withdraw(self, amount):
        if not self._open:
            raise ValueError('account not open')
        elif amount <= 0:
            raise ValueError('amount must be greater than 0')
        elif self.balance < amount:
            raise ValueError('amount must be less than balance')
        else:
            with self._mutex:
                self.balance -= amount
        
    def close(self):
        if not self._open:
            raise ValueError('account not open')
        self._open = False
