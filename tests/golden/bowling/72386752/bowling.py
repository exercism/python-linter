
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if not isinstance(pins, int) or not 0 <= pins <= 10:
            raise Exception("Invalid pin count")

        if self._is_complete():
            raise Exception("Game is already complete")

        tenth_start = self._tenth_start()

        # Frames 1 to 9
        if tenth_start is None:
            if self._needs_second_roll():
                if self.rolls[-1] + pins > 10:
                    raise Exception("Too many pins")

        # Frame 10
        else:
            tenth = self.rolls[tenth_start:]

            if len(tenth) == 1:
                if tenth[0] != 10 and tenth[0] + pins > 10:
                    raise Exception("Too many pins")

            elif len(tenth) == 2:
                first, second = tenth

                if first == 10:
                    if second != 10 and second + pins > 10:
                        raise Exception("Too many pins")

                elif first + second == 10:
                    pass

                else:
                    raise Exception("Game is already complete")

            elif len(tenth) >= 3:
                raise Exception("Game is already complete")

        self.rolls.append(pins)

    def _tenth_start(self):
        index = 0

        for _ in range(9):
            if index >= len(self.rolls):
                return None

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    return None
                index += 2

        return index

    def _needs_second_roll(self):
        index = 0

        for _ in range(9):
            if index >= len(self.rolls):
                return False

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    return True
                index += 2

        return False

    def _is_complete(self):
        tenth_start = self._tenth_start()

        if tenth_start is None:
            return False

        tenth = self.rolls[tenth_start:]

        if len(tenth) < 2:
            return False

        first, second = tenth[0], tenth[1]

        if first == 10 or first + second == 10:
            return len(tenth) == 3

        return len(tenth) == 2

    def score(self):
        if not self._is_complete():
            raise Exception("Game is incomplete")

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
