import random, string

class Robot:

    existing_names = set()
    
    def __init__(self):
        self.reset()

    def reset(self) :
        while True :
            name = "".join(random.choices(string.ascii_uppercase, k = 2))
            name += "".join(random.choices(string.digits, k = 3))

            if name not in Robot.existing_names :
                Robot.existing_names.add(name)
                self.name = name
                break
