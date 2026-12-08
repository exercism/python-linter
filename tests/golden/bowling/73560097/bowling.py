
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if not isinstance(pins, int) or pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins")

        if self.is_complete():
            raise IndexError("Cannot roll after game is over")

        index = 0

        for _ in range(9):
            if index >= len(self.rolls):
                break

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    break
                index += 2

        if index >= 18:
            tenth = self.rolls[index:]

            if len(tenth) == 1:
                if tenth[0] != 10 and tenth[0] + pins > 10:
                    raise ValueError("Invalid fill balls")

            elif len(tenth) == 2:
                first, second = tenth

                if first == 10:
                    if second != 10 and second + pins > 10:
                        raise ValueError("Invalid fill balls")

                elif first + second == 10:
                    pass

                else:
                    raise IndexError("Cannot throw bonus with an open tenth frame")

        elif self.rolls:
            previous = self.rolls[-1]

            if index == len(self.rolls) - 1 and previous != 10:
                if previous + pins > 10:
                    raise ValueError("Pin count exceeds pins on the lane")

        self.rolls.append(pins)

    def is_complete(self):
        index = 0

        for _ in range(9):
            if index >= len(self.rolls):
                return False

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    return False
                index += 2

        tenth = self.rolls[index:]

        if len(tenth) < 2:
            return False

        first, second = tenth[0], tenth[1]

        if first == 10 or first + second == 10:
            return len(tenth) == 3

        return len(tenth) == 2

    def score(self):
        if not self.is_complete():
            raise IndexError("Game is not complete")

        total = 0
        index = 0

        for _ in range(10):
            if self.rolls[index] == 10:
                total += 10 + self.rolls[index + 1] + self.rolls[index + 2]
                index += 1

            elif self.rolls[index] + self.rolls[index + 1] == 10:
                total += 10 + self.rolls[index + 2]
                index += 2

            else:
                total += self.rolls[index] + self.rolls[index + 1]
                index += 2

        return total
