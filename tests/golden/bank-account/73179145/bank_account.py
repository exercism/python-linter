class BankAccount:
    def __init__(self):
        pass

    def get_balance(self):
        pass

    def open(self):
        pass

    def deposit(self, amount):
        pass

    def withdraw(self, amount):
        pass

    def close(self):
        pass

import threading


class BankAccount:
    def __init__(self):
        self._balance = 0
        self._is_open = False
        # Lock so the read-check-write sequence in each operation is atomic
        self._lock = threading.Lock()

    def get_balance(self):
        with self._lock:
            self._require_open()
            return self._balance

    def open(self):
        with self._lock:
            if self._is_open:
                raise ValueError("account already open")
            self._is_open = True
            self._balance = 0

    def deposit(self, amount):
        with self._lock:
            self._require_open()
            if amount <= 0:
                raise ValueError("amount must be greater than 0")
            self._balance += amount

    def withdraw(self, amount):
        with self._lock:
            self._require_open()
            if amount <= 0:
                raise ValueError("amount must be greater than 0")
            if amount > self._balance:
                raise ValueError("amount must be less than balance")
            self._balance -= amount

    def close(self):
        with self._lock:
            self._require_open()
            self._is_open = False
            self._balance = 0

    def _require_open(self):
        if not self._is_open:
            raise ValueError("account not open")