import threading

class BankAccount:
    """
    Bank acccount with support for concurrents deposits and withdrawals
    """
    def __init__(self):
        self._open = False
        self._balance = 0
        self._mutex = threading.Lock()

    def get_balance(self):
        """
        Return the balance of the account
        """
        if not self._open:
            raise ValueError('account not open')

        return self._balance

    def open(self):
        """
        Open an account with 0 balance
        """
        if self._open:
            raise ValueError('account already open')   
        
        self._open = True

    def deposit(self, amount):
        """
        Deposit an amount into an open account
        """
        if not self._open:
            raise ValueError('account not open')
        elif amount <= 0:
            raise ValueError('amount must be greater than 0')
        
        with self._mutex:
            self._balance += amount

    def withdraw(self, amount):
        """
        Withdraw an amount from an open account
        """
        if not self._open:
            raise ValueError('account not open')
        elif amount <= 0:
            raise ValueError('amount must be greater than 0')
        elif self._balance < amount:
            raise ValueError('amount must be less than balance')
        
        with self._mutex:
            self._balance -= amount
        
    def close(self):
        """
        Close and account
        """
        if not self._open:
            raise ValueError('account not open')
        
        self._open = False
        self._balance = 0
