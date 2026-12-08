import random
class Character:
    def __init__(self):
        pass
        self.constitution = self.ability()
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self. charisma = self.ability()
        self.hitpoints = 10 + modifier(self.constitution)
        
    def dice(self, sum, max):
        for dice in range[6]:
            for i in range[4]:
                self.max = max[i[3]]
                sum += 1
                self.sum = max(sum)
    def dice_roll(strength, dexterity, constitution, intelligence, wisdom, charisma):
        for dice in range[36]:
            self.strength = dice.sum(max[sum])
            self.dexterity = dice.sum(max[sum])
            self.constitution = dice.sum(max[sum])
            self.intelligence = dice.sum(max[sum])
            self.wisdom = dice.sum(max[sum])
            self.charisma = dice.sum(max[sum])
    def ability(self):
        rolls = [random.randint(1,6) for i in range(4) ]
        total = sum(sorted(rolls)[1:])
        return total
        
def modifier(constitution):
    modifier = (constitution - 10)//2
    return modifier
        
                
        
        
    
