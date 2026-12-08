
import random

def modifier(value):
    return (value - 10) // 2


class Character:
    def __init__(self):
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()

        self.hitpoints = 10 + modifier(self.constitution)

    def ability(self):
        dice = []

        for i in range(4):
            dice.append(random.randint(1, 6))

        dice.sort()

        return dice[1] + dice[2] + dice[3]

