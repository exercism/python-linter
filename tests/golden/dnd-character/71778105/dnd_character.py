import random
import math

class Character:
    def __init__(self):
        self.hitpoints = 10
        self.abil = [0,0,0,0,0,0]
        for i in range(6):
            list_pts = []
            for _ in range(4):
                list_pts.append(random.randint(1, 6))
            list_pts = sorted(list_pts)
            list_pts.pop(0)
            self.abil[i] = sum(list_pts)
        self.strength = self.abil[0]
        self.dexterity = self.abil[1]
        self.constitution = self.abil[2]
        self.intelligence = self.abil[3]
        self.wisdom = self.abil[4]
        self.charisma = self.abil[5]

        self.hitpoints += math.floor((self.constitution - 10) / 2)

    def ability(self):
        self.list_ = []
        for _ in range(4):
            self.list_.append(random.randint(1, 6))
        self.list_ = sorted(self.list_)
        self.list_.pop(0)
        self.score = sum(self.list_)
        return self.score
        
            
def modifier(value):
    return math.floor((value - 10) / 2)
