class HighScores:
    def __init__(self, scores):
        self.scores = scores
        return None

    def personal_best(self):
        sorted_scores = sorted(self.scores)
        return sorted_scores[-1]

    def latest(self):
        return self.scores[-1]

    def personal_top_three(self):
        sorted_scores = sorted(self.scores)
        top3 = sorted_scores[-3:][::-1]
        return top3