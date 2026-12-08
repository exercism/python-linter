from random import randint
EXISTING_NAMES=[]
class Robot:
    def __init__(self):
        self.name = self.build_name()

    def reset(self):
        self.__init__()
    
    @staticmethod
    def build_name():
        while (True):
            liste = [ chr(randint(65,90)) for _ in range(2)] +[ str(randint(0,9)) for _ in range(3)]
            robot_name = "".join(liste)
            if robot_name not in EXISTING_NAMES:
                EXISTING_NAMES.append(robot_name)
                return robot_name

