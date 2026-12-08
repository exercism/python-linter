"""This module generates robot names"""
from random import randint

class Robot:
    """Randomly generate a name"""
    vault = set()

    def __init__(self) -> None:
        self.ID = [randint(65,90) for _ in range(2)] + [randint(100,999)]
        self.name = chr(self.ID[0]) + chr(self.ID[1]) + str(self.ID[2])

        if self.name in Robot.vault:
            self.reset()

        Robot.vault.add(self.name)
        
    def reset(self) -> None:
        self.__init__()