import random
import string


class Robot:
    used_names = set()

    def __init__(self):
        self._name = None

    @property
    def name(self):
        if self._name is None:
            self._name = self.generate_name()
        return self._name

    def generate_name(self):
        while True:
            letters = ''.join(random.choices(string.ascii_uppercase, k=2))
            numbers = ''.join(random.choices(string.digits, k=3))

            name = letters + numbers

            if name not in Robot.used_names:
                Robot.used_names.add(name)
                return name

    def reset(self):
        self._name = None
