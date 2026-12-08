class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("invalid number of pins")

        if pins < 0 or pins > 10:
            raise ValueError("invalid number of pins")

        if self._game_complete():
            raise IndexError("game is already complete")

        frame = 1
        index = 0

        while frame < 10 and index < len(self.rolls):
            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    break
                index += 2
            frame += 1

        if frame < 10:
            if index < len(self.rolls):
                if self.rolls[index] != 10 and self.rolls[index] + pins > 10:
                    raise ValueError("pin count exceeds frame limit")
        else:
            tenth = self.rolls[index:]

            if len(tenth) == 1:
                first = tenth[0]
                if first != 10 and first + pins > 10:
                    # The second roll may be a spare, so it is valid.
                    pass

            elif len(tenth) == 2:
                first, second = tenth

                if first == 10 and second != 10 and second + pins > 10:
                    raise ValueError("invalid fill balls")

                if first != 10 and first + second < 10:
                    raise IndexError(
                        "cannot throw bonus with an open tenth frame"
                    )

        self.rolls.append(pins)

    def _game_complete(self):
        frame = 1
        index = 0

        while frame < 10 and index < len(self.rolls):
            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    return False
                index += 2
            frame += 1

        if frame < 10:
            return False

        tenth = self.rolls[index:]

        if not tenth:
            return False

        first = tenth[0]

        if first == 10:
            return len(tenth) == 3

        if len(tenth) < 2:
            return False

        second = tenth[1]

        if first + second < 10:
            return len(tenth) == 2

        return len(tenth) == 3

    def score(self):
        if not self._game_complete():
            raise IndexError("cannot score an incomplete game")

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