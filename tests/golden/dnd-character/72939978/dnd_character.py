import random,math
class Character:
    def __init__(self):
        self.strength=self.ability()
        self.dexterity=self.ability()
        self.constitution=self.ability()
        self.intelligence=self.ability()
        self.wisdom=self.ability()
        self.charisma=self.ability()
        self.hitpoints=10+modifier(self.constitution)
    def ability(self):
        l=[]
        for i in range(4):
            l.append(random.randint(1, 6))
        l.sort()
        return sum(l[1:])
import random
def modifier(value):
    return math.floor((value-10)/2)
