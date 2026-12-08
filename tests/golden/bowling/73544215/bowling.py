
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("pins must be an integer")

        if pins < 0 or pins > 10:
            raise ValueError("pins must be between 0 and 10")

        rolls = self.rolls

        if self.is_complete():
            raise IndexError("cannot roll after the game is complete")

        # Find the beginning of the tenth frame.
        index = 0

        for frame in range(9):
            if index >= len(rolls):
                break

            if rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(rolls):
                    if rolls[index] + pins > 10:
                        raise ValueError("pin count exceeds remaining pins")

                    self.rolls.append(pins)
                    return

                index += 2

        # Validate the tenth frame.
        tenth = rolls[index:]

        if len(tenth) == 0:
            pass

        elif len(tenth) == 1:
            first = tenth[0]

            if first != 10 and first + pins > 10:
                raise ValueError("pin count exceeds remaining pins")

        elif len(tenth) == 2:
            first, second = tenth

            if first == 10:
                if second != 10 and second + pins > 10:
                    raise ValueError("invalid fill ball")

            elif first + second == 10:
                pass

            else:
                raise IndexError("cannot throw after an open tenth frame")

        else:
            raise IndexError("game is already complete")

        self.rolls.append(pins)

    def is_complete(self):
        rolls = self.rolls
        index = 0

        for frame in range(9):
            if index >= len(rolls):
                return False

            if rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(rolls):
                    return False
                index += 2

        tenth = rolls[index:]

        if len(tenth) == 0:
            return False

        if tenth[0] == 10:
            return len(tenth) == 3

        if len(tenth) < 2:
            return False

        if tenth[0] + tenth[1] == 10:
            return len(tenth) == 3

        return len(tenth) == 2

    def score(self):
        if not self.is_complete():
            raise IndexError("cannot score an incomplete game")

        rolls = self.rolls
        total = 0
        index = 0

        for frame in range(9):
            if rolls[index] == 10:
                total += 10 + rolls[index + 1] + rolls[index + 2]
                index += 1
            else:
                first = rolls[index]
                second = rolls[index + 1]

                if first + second == 10:
                    total += 10 + rolls[index + 2]
                else:
                    total += first + second

                index += 2

        total += sum(rolls[index:])

        return total
