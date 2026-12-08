class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins: int):
        if pins < 0:
            raise ValueError("Negative roll is invalid")
        if pins > 10:
            raise ValueError("Pin count exceeds maximum per roll")
        if self._is_game_complete():
            raise IndexError("Cannot roll after game is over")

        frames, current_frame_rolls = self._parse_frames()

        if len(frames) == 9:
            self._validate_tenth_frame_roll(current_frame_rolls, pins)
        else:
            if len(current_frame_rolls) == 1 and current_frame_rolls[0] + pins > 10:
                raise ValueError("Pin count exceeds maximum per frame")

        self.rolls.append(pins)

    def score(self) -> int:
        frames, current_frame_rolls = self._parse_frames()

        if len(frames) < 10 or current_frame_rolls:
            raise IndexError("Score cannot be taken until the end of the game")

        total = 0
        for frame_index in range(10):
            frame = frames[frame_index]
            if frame_index < 9:
                if frame[0] == 10:  # Strike
                    bonus_rolls = self._subsequent_rolls_after_frame(frame_index)
                    total += 10 + bonus_rolls[0] + bonus_rolls[1]
                elif sum(frame) == 10:  # Spare
                    bonus_rolls = self._subsequent_rolls_after_frame(frame_index)
                    total += 10 + bonus_rolls[0]
                else:
                    total += sum(frame)
            else:
                total += sum(frame)

        return total

    def _parse_frames(self):
        frames = []
        i = 0
        n = len(self.rolls)

        while i < n and len(frames) < 9:
            if self.rolls[i] == 10:
                frames.append([10])
                i += 1
            elif i + 1 < n:
                frames.append([self.rolls[i], self.rolls[i + 1]])
                i += 2
            else:
                return frames, self.rolls[i:]

        if len(frames) < 9:
            return frames, []

        tenth_rolls = self.rolls[i:]
        if self._is_tenth_frame_complete(tenth_rolls):
            frames.append(tenth_rolls)
            return frames, []

        return frames, tenth_rolls

    def _is_tenth_frame_complete(self, tenth_rolls) -> bool:
        if len(tenth_rolls) < 2:
            return False
        first, second = tenth_rolls[0], tenth_rolls[1]
        if first == 10 or first + second == 10:
            return len(tenth_rolls) == 3
        return len(tenth_rolls) == 2

    def _validate_tenth_frame_roll(self, tenth_rolls, pins: int):
        if not tenth_rolls:
            return

        first = tenth_rolls[0]
        if len(tenth_rolls) == 1:
            if first != 10 and first + pins > 10:
                raise ValueError("Pin count exceeds maximum per frame")
            return

        if len(tenth_rolls) == 2:
            second = tenth_rolls[1]
            if first == 10:
                if second != 10 and second + pins > 10:
                    raise ValueError("Two bonus rolls after a strike cannot score more than 10 points")
            elif first + second == 10:
                pass

    def _subsequent_rolls_after_frame(self, frame_index: int):
        frames, _ = self._parse_frames()
        rolls_after = []
        for idx in range(frame_index + 1, len(frames)):
            rolls_after.extend(frames[idx])
        _, pending = self._parse_frames()
        rolls_after.extend(pending)
        return rolls_after

    def _is_game_complete(self) -> bool:
        frames, _ = self._parse_frames()
        return len(frames) == 10