from random import randint
class Character:
    def __init__(self):
        self.ability = lambda : sum(sorted(list(randint(1, 6) for _ in range(3)))[1:])
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()
        self.hitpoints = modifier(self.constitution)+10
        
def modifier(value):
    return (value-10)//2
   
