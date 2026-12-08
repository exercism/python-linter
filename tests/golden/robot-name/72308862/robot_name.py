from random import *

class Robot:
    robot_names = set()
    
    def __init__(self):
        self.name = None
        self.reset()

    def reset(self):
        if self.name in Robot.robot_names:
            seed(random())
        self.name = ''.join([chr(randint(65, 90)) for _ in range(2)] + [str(randint(0, 9)) for _ in range(3)])
        Robot.robot_names.add(self.name)        
        return self.name
            

    

    
