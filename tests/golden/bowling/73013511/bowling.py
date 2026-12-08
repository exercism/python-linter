class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if pins < 0 or pins > 10:
            raise Exception("Invalid number of pins")

        index = 0

        # Validate first 9 frames
        for frame in range(9):
            if index >= len(self.rolls):
                break

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    if self.rolls[index] + pins > 10:
                        raise Exception("Invalid pin count")
                    break

                index += 2

        # Validate 10th frame
        if index >= len(self.rolls):
            self.rolls.append(pins)
            return

        tenth = self.rolls[index:]

        if len(tenth) >= 3:
            raise Exception("Game already finished")

        if len(tenth) == 1:
            if tenth[0] < 10 and tenth[0] + pins > 10:
                raise Exception("Invalid pin count")

        elif len(tenth) == 2:
            first, second = tenth

            if first != 10 and first + second < 10:
                raise Exception("Game already finished")

            if first == 10 and second < 10:
                if second + pins > 10:
                    raise Exception("Invalid pin count")

        self.rolls.append(pins)

    def score(self):
        total = 0
        index = 0

        # Check first 9 frames are complete
        for frame in range(9):
            if index >= len(self.rolls):
                raise Exception("Game not finished")

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    raise Exception("Game not finished")
                index += 2

        # Check 10th frame
        tenth = self.rolls[index:]

        if len(tenth) < 2:
            raise Exception("Game not finished")

        if tenth[0] == 10:
            if len(tenth) < 3:
                raise Exception("Game not finished")

        elif tenth[0] + tenth[1] == 10:
            if len(tenth) < 3:
                raise Exception("Game not finished")

        elif len(tenth) != 2:
            raise Exception("Invalid game")

        # Calculate score
        index = 0

        for frame in range(10):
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