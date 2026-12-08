from random import randint

class Robot:
    vault = set()

    def __init__(self) -> None:
        self.ID = self.new_ID()
        self.name = chr(self.ID[0]) + chr(self.ID[1]) + str(self.ID[2])

        if self.name in Robot.vault:
            self.reset()

        Robot.vault.add(self.name)
        
    def new_ID(self) -> list[int]:
        return [randint(65,90) for _ in range(2)] + [randint(100,999)]
        
    def reset(self) -> None:
        self.__init__()