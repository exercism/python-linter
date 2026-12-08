import random

class Character:
    def __init__(self):
        self.strength = Character.ability(self)
        self.dexterity = Character.ability(self)
        self.constitution = Character.ability(self)
        self.intelligence = Character.ability(self)
        self.wisdom = Character.ability(self)
        self.charisma = Character.ability(self)
        self.hitpoints = 10 + modifier(self.constitution)

    def roll_dice():
        return random.randrange(1, 7)

    def ability(self):
        dice_rolls = []

        for count in range(0, 4):
            dice_rolls.append(Character.roll_dice())

        dice_rolls.sort()
        dice_rolls.pop(0)
        
        return sum(dice_rolls)

def modifier(value):
    return (value - 10) // 2

char1 = Character()
print(char1.constitution)