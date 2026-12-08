import random
import string

class Robot:
    all_names = []

    def generate_name():
        number = ""
        letter = ""
        for n in range(3):
            number += str(random.randrange(0, 9))
    
        for n in range(2):
            letter += str(random.choice(string.ascii_letters)).upper()
        return letter + number
        
    def __init__(self):
        proposed_name = Robot.generate_name()
        while proposed_name in Robot.all_names:
            proposed_name = Robot.generate_name()

        self.name = proposed_name
        Robot.all_names.append(self.name)

    def reset (self):
        self.name = ""
        Robot.__init__(self)
            
