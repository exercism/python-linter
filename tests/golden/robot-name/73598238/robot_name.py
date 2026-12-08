
import random
import string


used_names = set()


class Robot:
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
            digits = ''.join(random.choices(string.digits, k=3))

            new_name = letters + digits

            if new_name not in used_names:
                used_names.add(new_name)
                return new_name

    def reset(self):
        self._name = None


# Example and test cases
robot1 = Robot()
robot2 = Robot()

print("Robot 1:", robot1.name)
print("Robot 2:", robot2.name)

robot1.reset()
print("Robot 1 after reset:", robot1.name)

print("Are names unique?", robot1.name != robot2.name)
