
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("Invalid number of pins")

        if pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins")

        if len(self.rolls) >= 21:
            raise ValueError("Game is already complete")

        # Validate pins against the previous roll in the same frame.
        if len(self.rolls) % 2 == 1:
            previous = self.rolls[-1]

            # The second roll of a frame cannot exceed remaining pins.
            # Exception: a strike starts a new frame.
            if previous != 10 and previous + pins > 10:
                raise ValueError("Pin count exceeds pins on the lane")

        self.rolls.append(pins)

        # Validate tenth-frame rules.
        if len(self.rolls) >= 19:
            self._validate_tenth_frame()

    def _validate_tenth_frame(self):
        rolls = self.rolls[18:]

        if len(rolls) == 2:
            first, second = rolls

            if first != 10 and first + second > 10:
                self.rolls.pop()
                raise ValueError("Invalid tenth frame")

        elif len(rolls) == 3:
            first, second, third = rolls

            if first == 10:
                if second != 10 and second + third > 10:
                    self.rolls.pop()
                    raise ValueError("Invalid bonus rolls")

            elif first + second == 10:
                pass

            else:
                self.rolls.pop()
                raise ValueError("Bonus roll not allowed")

    def score(self):
        if len(self.rolls) < 12:
            raise ValueError("Score cannot be taken until the end of the game")

        total = 0
        roll_index = 0

        for frame in range(10):

            # Strike
            if self.rolls[roll_index] == 10:
                total += (
                    10
                    + self.rolls[roll_index + 1]
                    + self.rolls[roll_index + 2]
                )
                roll_index += 1

            # Spare
            elif (
                self.rolls[roll_index]
                + self.rolls[roll_index + 1]
                == 10
            ):
                total += 10 + self.rolls[roll_index + 2]
                roll_index += 2

            # Open frame
            else:
                total += (
                    self.rolls[roll_index]
                    + self.rolls[roll_index + 1]
                )
                roll_index += 2

        return total
        
