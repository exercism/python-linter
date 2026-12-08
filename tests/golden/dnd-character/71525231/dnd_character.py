"""Module for random number generation"""
import random
    
class Character:
    """Class for character stat creation"""
    @staticmethod
    def ability():
        rolls=[]
        stat=0
        for stat in range(4):
            rolls.append(random.randint(1,6))
        rolls.sort()
        rolls.pop(0)
        stat = sum(rolls)
        return stat
    def __init__(self):
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()
        self.modifier = self.ability()
        self.hitpoints = 10 + modifier(self.constitution)

def modifier(constitution):
    return (constitution - 10) // 2