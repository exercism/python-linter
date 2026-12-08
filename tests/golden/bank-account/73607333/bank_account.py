class BankAccount:
    def __init__(self):
        self._balance = 0
        self._is_open = False

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, new_balance):
        if new_balance < 0:
            raise ValueError('Invalid balance')
        self._balance = new_balance

    @property
    def is_open(self):
        return self._is_open

    @is_open.setter
    def is_open(self, new_status):
        self._is_open = new_status

    def get_balance(self):
        if self._is_open:
            return self._balance
        raise ValueError('account not open')

    def open(self):
        if self._is_open:
            raise ValueError('account already open')
        self._is_open = True

    def deposit(self, amount):
        if not self._is_open:
            raise ValueError('account not open')
        if amount <= 0:
            raise ValueError('amount must be greater than 0')
        self._balance += amount            

    def withdraw(self, amount):
        if not self._is_open:
            raise ValueError('account not open')
        if amount > self._balance:
            raise ValueError('amount must be less than balance')
        elif amount < 0:
            raise ValueError('amount must be greater than 0')
        self._balance -= amount
            
    def close(self):
        if not self._is_open:
            raise ValueError('account not open')
        self.withdraw(self._balance)
        self._is_open = False
            