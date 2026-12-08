import random, string

class Robot:

    existing_names = []
    
    def __init__(self):
        self._name = None

    def generate_name(self) :
        letter = [random.choice(string.ascii_uppercase) for _ in range(2)]
        number = [str(random.randint(0,9)) for _ in range(3)]
        name = "".join(letter + number)
        return name

    @property
    def name(self) :

        if self._name :
            return self._name

        else :
            name = self.generate_name()
            while name in Robot.existing_names :
                name = self.generate_name()
            
            self._name = name
            Robot.existing_names.append(name)
            return name

    def reset(self) :
        if self._name is not None :
            self._name = None
        
