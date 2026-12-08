
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def is_game_over(self):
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

        # Tenth frame.
        if index >= len(self.rolls):
            return False

        first = self.rolls[index]

        if first == 10:
            # Strike: two bonus rolls are required.
            return len(self.rolls) >= index + 3

        if index + 1 >= len(self.rolls):
            return False

        second = self.rolls[index + 1]

        if first + second == 10:
            # Spare: one bonus roll is required.
            return len(self.rolls) >= index + 3

        # Open frame: no bonus rolls.
        return True

    def roll(self, pins):
        if self.is_game_over():
            raise IndexError("cannot roll after game is over")

        if not isinstance(pins, int) or isinstance(pins, bool) or not 0 <= pins <= 10:
            raise ValueError("pins must have a value from 0 to 10")

        index = 0

        # Find the current frame among the first nine.
        for _ in range(9):
            if index >= len(self.rolls):
                break

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    # Second roll of the current frame.
                    if self.rolls[index] + pins > 10:
                        raise ValueError("pin count exceeds pins on the lane")
                    break

                index += 2

        else:
            # Validate tenth-frame rolls.
            tenth = self.rolls[index:]

            if len(tenth) == 1:
                if tenth[0] < 10 and tenth[0] + pins > 10:
                    raise ValueError("pin count exceeds pins on the lane")

            elif len(tenth) == 2:
                first, second = tenth

                # Strike followed by a non-strike:
                # third roll uses the remaining pins.
                if first == 10 and second < 10:
                    if second + pins > 10:
                        raise ValueError("pin count exceeds pins on the lane")

        self.rolls.append(pins)

    def score(self):
        if not self.is_game_over():
            raise IndexError("cannot score before game is over")

        total = 0
        index = 0

        # Score the first nine frames.
        for _ in range(9):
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

        # Add the tenth frame and its bonus rolls.
        total += sum(self.rolls[index:])

        return total
