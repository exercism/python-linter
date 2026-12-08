class HighScores:
    def __init__(self, scores):
        self.scores = scores
    def scores(self):
        return self.scores
    def personal_best(self) -> int:
        return max(self.scores)
    def latest(self) -> int:
        return self.scores[-1]
    def personal_top_three(self) -> list[int]:
        if len(self.scores) < 3:
            return sorted(self.scores, reverse=True)[:len(self.scores)]
        return sorted(self.scores, reverse=True)[:3]

