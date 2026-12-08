class BankAccount:
    def __init__(self):
        self.closed = True
        self.debits = 0
        self.credits = 0

        
    
    def get_balance(self):
        if self.closed:
            raise ValueError("account not open")
        return self.debits - self.credits

    def open(self):
        if self.close:
            self.closed = False
        else:
            raise ValueError("account already open")

    def deposit(self, amount):
        if self.closed:
            raise ValueError("account not open")
        
        if amount <= 0:
            raise ValueError("amount must be greater than 0")
        self.debits += amount

    def withdraw(self, amount):
        if self.closed:
            raise ValueError("account not open")
        if self.get_balance() - amount < 0:
            raise ValueError("amount must be less than balance")
        self.credits -= amount

    def close(self):
        if not self.close:
            self.closed = True
            self.debits = 0
            self.credits = 0
        else:
            raise ValueError("account already closed")



