class HighScores:
    def __init__(self, scores):
        self.scores = scores
        pass

    def scores(self):
        pass

    def latest(self):
        return self.scores[-1]

    def personal_best(self):
        return max(self.scores)

    def personal_top_three(self):
        return sorted(self.scores, reverse=True)[0:3]