import random

class Character:
    def __init__(self):
        self.strength = sum(sorted([ random.randint(1,6) for i in list(range(0, 4)) ])[1:])
        self.dexterity = sum(sorted([ random.randint(1,6) for i in list(range(0, 4)) ])[1:])
        self.constitution = sum(sorted([ random.randint(1,6) for i in list(range(0, 4)) ])[1:])
        self.intelligence = sum(sorted([ random.randint(1,6) for i in list(range(0, 4)) ])[1:])
        self.wisdom = sum(sorted([ random.randint(1,6) for i in list(range(0, 4)) ])[1:])
        self.charisma = sum(sorted([ random.randint(1,6) for i in list(range(0, 4)) ])[1:])
        self.hitpoints = 10 + modifier(self.constitution)
    def ability(self):
        self.score = random.choice([self.strength, self.dexterity, self.constitution, self.intelligence, self.wisdom, self.charisma])
        return(self.score)

def modifier(value):
    return((value -10)//2)
