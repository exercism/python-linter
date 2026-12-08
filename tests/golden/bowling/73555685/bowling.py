
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def _game_finished(self):
        index = 0

        # Check the first nine frames.
        for _ in range(9):
            if index >= len(self.rolls):
                return False

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    return False
                index += 2

        # Check the tenth frame.
        tenth = self.rolls[index:]

        if len(tenth) < 2:
            return False

        if tenth[0] == 10:
            return len(tenth) == 3

        if tenth[0] + tenth[1] == 10:
            return len(tenth) == 3

        return len(tenth) == 2

    def roll(self, pins):
        if self._game_finished():
            raise IndexError("cannot roll after game is over")

        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("invalid number of pins")

        if pins < 0:
            raise ValueError("invalid number of pins")

        if pins > 10:
            raise ValueError("pin count exceeds pins on the lane")

        index = 0

        # Find the current frame among the first nine frames.
        for _ in range(9):
            if index >= len(self.rolls):
                break

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    break
                index += 2

        # Validate the tenth frame.
        if index < len(self.rolls) or index == len(self.rolls) and index > 0:
            tenth = self.rolls[index:]

            if len(tenth) == 1:
                first = tenth[0]

                if first < 10 and first + pins > 10:
                    raise ValueError("pin count exceeds pins on the lane")

            elif len(tenth) == 2:
                first, second = tenth

                if first < 10 and first + second < 10:
                    raise IndexError(
                        "cannot throw bonus with an open tenth frame"
                    )

                if first < 10 and first + second > 10:
                    raise ValueError("invalid fill balls")

                if first == 10 and second < 10:
                    if second + pins > 10:
                        raise ValueError("invalid fill balls")

            self.rolls.append(pins)
            return

        # Validate an ordinary frame.
        if len(self.rolls) > index and self.rolls[index] != 10:
            first = self.rolls[index]

            if first + pins > 10:
                raise ValueError("pin count exceeds pins on the lane")

        self.rolls.append(pins)

    def score(self):
        if not self._game_finished():
            raise IndexError("cannot score before game is over")

        total = 0
        index = 0

        for _ in range(10):
            if self.rolls[index] == 10:
                total += (
                    10
                    + self.rolls[index + 1]
                    + self.rolls[index + 2]
                )
                index += 1

            elif self.rolls[index] + self.rolls[index + 1] == 10:
                total += 10 + self.rolls[index + 2]
                index += 2

            else:
                total += self.rolls[index] + self.rolls[index + 1]
                index += 2

        return total
