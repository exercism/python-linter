class BowlingGame:
    def __init__(self):
        self.total = 0
        self.howmany = 0
        self.strike = 0
        self.frame = 0
        self.saved = 0
        self.rolls = []
        self.bonus = 0
        self.frame_count = 0
        self.finished = False

    def roll(self, pins):
        if self.finished:
            raise ValueError("Game already finished")
    
        if pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins")
    
        # Bonus rolls in the tenth frame
        if self.frame_count == 10:
            if self.bonus == 0:
                raise ValueError("No bonus rolls allowed")
    
            # Second bonus roll after a strike
            if self.bonus == 1 and self.saved != 10:
                if self.saved + pins > 10:
                    raise ValueError("Invalid second bonus roll")
    
            self.rolls.append(pins)
            self.howmany += 1
            self.bonus -= 1
            self.saved = pins
    
            if self.bonus == 0:
                self.finished = True
    
            return
    
        # First roll
        if self.frame == 0:
            self.rolls.append(pins)
            self.howmany += 1
    
            if pins == 10:
                self.frame_count += 1
                self.saved = 0
    
                if self.frame_count == 10:
                    self.bonus = 2
            else:
                self.frame = 1
                self.saved = pins
    
        # Second roll
        else:
            if self.saved + pins > 10:
                raise ValueError("Two rolls cannot exceed 10 pins")
    
            is_spare = self.saved + pins == 10
    
            self.rolls.append(pins)
            self.howmany += 1
    
            self.frame_count += 1
            self.frame = 0
            self.saved = 0
    
            if self.frame_count == 10:
                if is_spare:
                    self.bonus = 1
                else:
                    self.finished = True
    def score(self):
        if not self.finished:
            raise ValueError("Game is incomplete")

        total = 0
        roll = 0

        for frame in range(10):
            if self.rolls[roll] == 10:
                total += 10 + self.rolls[roll + 1] + self.rolls[roll + 2]
                roll += 1

            elif self.rolls[roll] + self.rolls[roll + 1] == 10:
                total += 10 + self.rolls[roll + 2]
                roll += 2

            else:
                total += self.rolls[roll] + self.rolls[roll + 1]
                roll += 2

        return total