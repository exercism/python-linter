
import random
import string


class Robot:
    used_names = set()

    def __init__(self):
        self._name = None

    @property
    def name(self):
        if self._name is None:
            while True:
                letters = random.choice(string.ascii_uppercase)
                letters = letters + random.choice(string.ascii_uppercase)

                digits = str(random.randint(0, 999)).zfill(3)

                new_name = letters + digits

                if new_name not in Robot.used_names:
                    Robot.used_names.add(new_name)
                    self._name = new_name
                    break

        return self._name

    def reset(self):
        self._name = None
