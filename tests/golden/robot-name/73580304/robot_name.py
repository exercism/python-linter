import random
import string

namelist = set()

class Robot:
    def __init__(self):
        self.name = self.get_name()

    def get_name(self):
        while True:
            letters = "".join(random.choices(string.ascii_uppercase, k=2))
            digits = "".join(random.choices(string.digits, k=3))
            namer = letters + digits
            if namer not in namelist:
                namelist.add(namer)
                return namer

    def reset(self):
        self.name = self.get_name()
