
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if pins < 0 or pins > 10:
            raise ValueError("pins must be between 0 and 10")

        frame = 0
        i = 0

        while frame < 9 and i < len(self.rolls):
            if self.rolls[i] == 10:
                i += 1
            elif i + 1 < len(self.rolls):
                if self.rolls[i] + self.rolls[i + 1] > 10:
                    raise ValueError("pin count exceeds remaining pins")
                i += 2
            else:
                break
            frame += 1

        if frame < 9:
            if i < len(self.rolls) and self.rolls[i] != 10:
                if pins + self.rolls[i] > 10:
                    raise ValueError("pin count exceeds remaining pins")
            self.rolls.append(pins)
            return

        n = len(self.rolls) - i

        if n == 0:
            self.rolls.append(pins)
        elif n == 1:
            first = self.rolls[i]
            if first != 10 and first + pins > 10:
                raise ValueError("invalid fill balls")
            self.rolls.append(pins)
        elif n == 2:
            first, second = self.rolls[i:i + 2]
            if first == 10 and second != 10 and second + pins > 10:
                raise ValueError("invalid fill balls")
            if first != 10 and first + second != 10:
                raise IndexError("cannot throw bonus with an open tenth frame")
            self.rolls.append(pins)
        else:
            raise IndexError("cannot roll after game is complete")

    def score(self):
        total = 0
        i = 0

        for frame in range(9):
            if i >= len(self.rolls):
                raise IndexError("game is not complete")

            if self.rolls[i] == 10:
                total += 10 + self.rolls[i + 1] + self.rolls[i + 2]
                i += 1
            elif i + 1 < len(self.rolls):
                if self.rolls[i] + self.rolls[i + 1] == 10:
                    total += 10 + self.rolls[i + 2]
                else:
                    total += self.rolls[i] + self.rolls[i + 1]
                i += 2
            else:
                raise IndexError("game is not complete")

        tenth = self.rolls[i:]

        if len(tenth) == 2 and tenth[0] + tenth[1] < 10:
            total += sum(tenth)
        elif len(tenth) == 3 and (
            tenth[0] == 10 or tenth[0] + tenth[1] == 10
        ):
            total += sum(tenth)
        else:
            raise IndexError("game is not complete")

        return total
