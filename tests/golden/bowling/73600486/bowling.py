
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def _tenth_frame_start(self):
        """Find the position where the tenth frame begins."""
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

    def roll(self, pins):
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("Pins must be an integer")

        if pins < 0 or pins > 10:
            raise ValueError("Pins must be between 0 and 10")

        tenth_start = self._tenth_frame_start()

        # First nine frames
        if tenth_start is None:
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

            # First ball of a frame
            if index == len(self.rolls):
                self.rolls.append(pins)
                return

            # Second ball of a frame
            if self.rolls[index] + pins > 10:
                raise ValueError("Pin count exceeds remaining pins")

            self.rolls.append(pins)
            return

        # Tenth frame
        tenth = self.rolls[tenth_start:]
        count = len(tenth)

        if count == 0:
            self.rolls.append(pins)
            return

        if count == 1:
            first = tenth[0]

            if first != 10 and first + pins > 10:
                raise ValueError("Pin count exceeds remaining pins")

            self.rolls.append(pins)
            return

        if count == 2:
            first, second = tenth

            if first == 10:
                # Two strikes allow any third roll.
                # Otherwise, the second and third rolls share ten pins.
                if second != 10 and second + pins > 10:
                    raise ValueError("Invalid fill ball")

                self.rolls.append(pins)
                return

            if first + second == 10:
                # Spare: one bonus ball is allowed.
                self.rolls.append(pins)
                return

            raise ValueError("Cannot roll after an open tenth frame")

        raise ValueError("Game is already complete")

    def score(self):
        tenth_start = self._tenth_frame_start()

        if tenth_start is None:
            raise ValueError("Game is not complete")

        tenth = self.rolls[tenth_start:]

        if not tenth:
            raise ValueError("Game is not complete")

        first = tenth[0]

        if first == 10:
            if len(tenth) != 3:
                raise ValueError("Game is not complete")

        elif len(tenth) >= 2 and first + tenth[1] == 10:
            if len(tenth) != 3:
                raise ValueError("Game is not complete")

        else:
            if len(tenth) != 2:
                raise ValueError("Game is not complete")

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
                total += (
                    10
                    + self.rolls[index + 2]
                )
                index += 2

            else:
                total += (
                    self.rolls[index]
                    + self.rolls[index + 1]
                )
                index += 2

        # Add the tenth frame, including bonus rolls.
        total += sum(tenth)

        return total
