from enum import Enum
class GameState(Enum):
    IN_PROGRESS = 0
    OVER = 1

class BowlingGame:
    def __init__(self):
        self.rolls = []

        # Maintain state of the frame and which ball in the frame
        self.curr_frame = 1
        self.ball = 1
        self.pins_left = 10
        self.state = GameState.IN_PROGRESS

    def _valid_roll(self, pins):
        if self.state == GameState.OVER:
            raise ValueError('Game is over')

        if pins > self.pins_left or pins < 0:
            raise ValueError('Invalid number of pins')

    def _handle_frame10(self,pins):

        self.pins_left -= pins
        if self.pins_left == 0:
            self.pins_left = 10

        # Ball count and game over
        if self.ball == 3:
            self.state = GameState.OVER
        elif self.ball == 2 and sum(self.rolls[-2:]) < 10:
            self.state = GameState.OVER    # open frame: no fill ball
        else:
            self.ball += 1

    def _advance_frame_ball(self,pins):
        if self.curr_frame < 10 :
            # Strike
            if self.ball == 1:
                if pins == 10:
                    self.curr_frame += 1
                    self.pins_left = 10
                else:
                    self.pins_left = 10 - pins
                    self.ball = 2

            elif self.ball == 2:
                self.curr_frame += 1
                self.ball = 1
                self.pins_left = 10
        else:
            self._handle_frame10(pins)

    def roll(self, pins):

        # Check if pins is a valid one
        self._valid_roll(pins)

        # Record
        self.rolls.append(pins)

        # Advance frame and ball
        self._advance_frame_ball(pins)

    def score(self):
        if self.state == GameState.IN_PROGRESS:
            raise ValueError('Game still in progress')
        
        self.score_final = 0
        i = 0
        for _ in range(10):
            if self.rolls[i] == 10:
                self.score_final += self.rolls[i] + self.rolls[i+1] + self.rolls[i+2]
                i = i+1

            elif self.rolls[i] + self.rolls[i+1] == 10:
                self.score_final += 10 + self.rolls[i+2]
                i = i+2

            else:
                self.score_final += self.rolls[i] + self.rolls[i + 1]
                i += 2

        return self.score_final
