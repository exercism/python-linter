"""Generate a Dungeons & Dragons character."""

from random import randint


def modifier(score):
    """Calculate the ability modifier for a score."""
    return (score - 10) // 2


class Character:
    """Represent a character with six randomly generated abilities."""

    def __init__(self):
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()

    def ability(self):
        """Roll four six-sided dice and sum the highest three."""
        rolls = sorted(randint(1, 6) for _ in range(4))
        return sum(rolls[1:])

    @property
    def hitpoints(self):
        """Return hitpoints based on the constitution modifier."""
        return 10 + modifier(self.constitution)