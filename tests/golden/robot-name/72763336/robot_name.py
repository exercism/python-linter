import random, string

class Robot:

    existing_names = set()
    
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

        while True :
            name = self.generate_name()
            if name not in Robot.existing_names :
                self._name = name
                Robot.existing_names.add(name)
                break

        return name
            
    def reset(self) :
        self._name = None
        
