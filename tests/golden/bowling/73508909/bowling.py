class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if not isinstance(pins, int) or pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins")

        rolls = self.rolls

        if self.is_game_over():
            raise ValueError("Cannot roll after game is over")

        # Find the start of the tenth frame
        i = 0
        for _ in range(9):
            if i >= len(rolls):
                break
            if rolls[i] == 10:
                i += 1
            else:
                if i + 1 >= len(rolls):
                    break
                i += 2

        # Validate frames 1 to 9
        if i < len(rolls):
            if rolls[i] != 10 and i + 1 == len(rolls):
                if rolls[i] + pins > 10:
                    raise ValueError("Pin count exceeds pins on the lane")

        # Validate tenth frame
        if i < len(rolls):
            tenth = rolls[i:]

            if len(tenth) == 1:
                if tenth[0] != 10 and tenth[0] + pins > 10:
                    raise ValueError("Pin count exceeds pins on the lane")

            elif len(tenth) == 2:
                first, second = tenth

                if first == 10:
                    if second != 10 and second + pins > 10:
                        raise ValueError("Invalid bonus roll")
                elif first + second == 10:
                    pass
                else:
                    raise ValueError("Invalid bonus roll")

        self.rolls.append(pins)

    def is_game_over(self):
        rolls = self.rolls
        i = 0

        for _ in range(9):
            if i >= len(rolls):
                return False

            if rolls[i] == 10:
                i += 1
            else:
                if i + 1 >= len(rolls):
                    return False
                i += 2

        if len(rolls) <= i:
            return False

        first = rolls[i]

        if first == 10:
            return len(rolls) >= i + 3

        if len(rolls) <= i + 1:
            return False

        second = rolls[i + 1]

        if first + second == 10:
            return len(rolls) >= i + 3

        return True

    def score(self):
        if not self.is_game_over():
            raise ValueError("Score cannot be taken until the end of the game")

        rolls = self.rolls
        total = 0
        i = 0

        for _ in range(10):
            if rolls[i] == 10:
                total += 10 + rolls[i + 1] + rolls[i + 2]
                i += 1
            elif rolls[i] + rolls[i + 1] == 10:
                total += 10 + rolls[i + 2]
                i += 2
            else:
                total += rolls[i] + rolls[i + 1]
                i += 2

        return total
        