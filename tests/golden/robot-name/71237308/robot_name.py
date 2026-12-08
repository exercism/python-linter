import random, string

class Robot:
    
    def __init__(self):

        self.name = self.randname()

    def reset(self):

        self.name = self.randname()

    def randname(self):

        random.seed()
        return ''.join(random.choices(string.ascii_uppercase, k=2) + random.choices(string.digits, k=3))