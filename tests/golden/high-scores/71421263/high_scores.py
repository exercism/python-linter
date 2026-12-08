class HighScores:
    def __init__(self, scores):
        self.scores = scores
    def latest(self):
        return self.scores[-1]
    def personal_best(self):
        return max(self.scores)
    def personal_top_three(self):
        score = self.scores.copy()
        return [score.pop(score.index(max(score))) for _ in range(3) if score != []]
    def scores(self):
        return self.scores