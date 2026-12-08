class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if pins < 0:
            raise ValueError("negative roll is invalid")

        if pins > 10:
            raise ValueError("pin count exceeds pins on the lane")

        rolls = self.rolls + [pins]
        index = 0

        for frame in range(10):
            if index >= len(rolls):
                break

            first = rolls[index]

            if frame < 9:
                if first == 10:
                    index += 1
                    continue

                if index + 1 >= len(rolls):
                    break

                second = rolls[index + 1]

                if first + second > 10:
                    raise ValueError(
                        "pin count exceeds pins on the lane"
                    )

                index += 2

            else:
                if first == 10:
                    if index + 1 >= len(rolls):
                        break

                    second = rolls[index + 1]

                    if index + 2 >= len(rolls):
                        break

                    third = rolls[index + 2]

                    if second != 10 and second + third > 10:
                        raise ValueError("invalid fill balls")

                    index += 3

                else:
                    if index + 1 >= len(rolls):
                        break

                    second = rolls[index + 1]

                    if first + second > 10:
                        raise ValueError(
                            "pin count exceeds pins on the lane"
                        )

                    if first + second == 10:
                        if index + 2 >= len(rolls):
                            break

                        index += 3

                    else:
                        index += 2

                if index < len(rolls):
                    raise IndexError(
                        "cannot throw bonus with an open tenth frame"
                    )

        self.rolls.append(pins)

    def score(self):
        rolls = self.rolls
        score = 0
        index = 0

        for frame in range(10):
            if index >= len(rolls):
                raise IndexError("score cannot be taken until the end of the game")

            if rolls[index] == 10:
                if index + 2 >= len(rolls):
                    raise IndexError(
                        "score cannot be taken until the end of the game"
                    )

                score += 10 + rolls[index + 1] + rolls[index + 2]
                index += 1

            else:
                if index + 1 >= len(rolls):
                    raise IndexError(
                        "score cannot be taken until the end of the game"
                    )

                frame_score = rolls[index] + rolls[index + 1]

                if frame_score == 10:
                    if index + 2 >= len(rolls):
                        raise IndexError(
                            "score cannot be taken until the end of the game"
                        )

                    score += 10 + rolls[index + 2]

                else:
                    score += frame_score

                index += 2

        return score