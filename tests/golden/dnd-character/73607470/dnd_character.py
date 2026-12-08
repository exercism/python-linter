import math
import random


def modifier(value: int) -> int:
    return math.floor((value - 10) / 2)


class Character:
    def __init__(self) -> None:
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()
        self.hitpoints = 10 + modifier(self.constitution)

    def ability(self) -> int:
        rolls = sorted(random.randint(1, 6) for _ in range(4))
        return sum(rolls[1:])