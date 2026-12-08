from string import ascii_uppercase as letters
import random as rand

class Robot:
    used_names = set()
    
    def __init__(self):
        self.name = Robot.generate_name()

    def reset(self):
        self.__init__()
        
    @classmethod
    def generate_name(cls):
        name = rand.choice(letters) + rand.choice(letters) + f'{rand.randint(0,1000):03}'
        while name in cls.used_names:
            name = rand.choice(letters) + rand.choice(letters) + f'{rand.randint(0,1000):03}'
        cls.used_names.add(name)
        return name