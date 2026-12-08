import random

class Character:
    def __init__(self):
        self.strength = roll_dice()
        self.dexterity = roll_dice()
        self.constitution = roll_dice()
        self.intelligence = roll_dice()
        self.wisdom = roll_dice()
        self.charisma = roll_dice()
        self.modifier = modifier(self.constitution)
        self.hitpoints = 10 + self.modifier

    def ability(self):
        ability = random.choice([
            self.strength,
            self.dexterity,
            self.constitution,
            self.intelligence,
            self.wisdom,
            self.charisma
        ])
        return ability
def modifier(value):
    return (value - 10) // 2

def roll_dice():
    rolls = []
    for i in range(4):
        rolls.append(random.randint(1, 6))
    return sum(sorted(rolls)[1:])