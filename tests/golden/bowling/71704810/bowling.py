class BowlingGame:
    def __init__(self):
        self.rolls = []
        self.current_frame = 1
        self.pins_in_current_frame = 0
        self.is_new_frame = True
        self.frame_throws = 0  # nombre de lancers dans la frame courante (hors 10e)
        self.tenth_frame_rolls = []  # lancers spécifiques à la 10e frame
        self.game_over = False

    def roll(self, pins):
        if pins < 0 or pins > 10:
            raise ValueError("invalid number of pins")

        if self.game_over:
            raise IndexError("cannot roll after game is over")

        if self.current_frame < 10:
            self._roll_normal_frame(pins)
        else:
            self._roll_tenth_frame(pins)

        self.rolls.append(pins)

    def _roll_normal_frame(self, pins):
        if self.frame_throws == 0:
            if pins == 10:  # strike
                self.frame_throws = 0
                self.current_frame += 1
            else:
                self.pins_in_current_frame = pins
                self.frame_throws = 1
        else:
            if self.pins_in_current_frame + pins > 10:
                raise ValueError("two rolls in a frame cannot exceed 10")
            self.pins_in_current_frame = 0
            self.frame_throws = 0
            self.current_frame += 1

    def _roll_tenth_frame(self, pins):
        self.tenth_frame_rolls.append(pins)
        n = len(self.tenth_frame_rolls)

        if n == 1:
            return
        if n == 2:
            first, second = self.tenth_frame_rolls
            if first != 10 and first + second > 10:
                raise ValueError("two rolls in a frame cannot exceed 10")
            if first != 10 and first + second < 10:
                self.game_over = True  # frame ouverte, pas de bonus
            return
        if n == 3:
            first, second, third = self.tenth_frame_rolls
            if first == 10 and second != 10 and second + third > 10:
                raise ValueError("invalid fill balls")
            self.game_over = True
            return

        raise IndexError("cannot throw bonus with an open tenth frame")

    def score(self):
        total = 0
        i = 0
        for frame in range(10):
            if self.rolls[i] == 10:  # strike
                total += 10 + self.rolls[i + 1] + self.rolls[i + 2]
                i += 1
            elif self.rolls[i] + self.rolls[i + 1] == 10:  # spare
                total += 10 + self.rolls[i + 2]
                i += 2
            else:  # frame ouverte
                total += self.rolls[i] + self.rolls[i + 1]
                i += 2
        return total