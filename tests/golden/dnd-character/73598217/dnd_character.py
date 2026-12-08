
import random


def modifier(constitution):
    return (constitution - 10) // 2


def ability():
    rolls = [random.randint(1, 6) for _ in range(4)]
    rolls.sort(reverse=True)
    return sum(rolls[:3])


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
        return ability()


# Example and test cases
character = Character()

print("Strength:", character.strength)
print("Dexterity:", character.dexterity)
print("Constitution:", character.constitution)
print("Intelligence:", character.intelligence)
print("Wisdom:", character.wisdom)
print("Charisma:", character.charisma)
print("Hitpoints:", character.hitpoints)

print("Modifier:", modifier(3))
print("Ability:", ability())
print("Character ability:", Character().ability())
