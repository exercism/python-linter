class HighScores:
    def __init__(self, scores):
        self.scores = scores

    def latest(self):
        return self.scores[-1]

    def personal_best(self):
        return max(self.scores)

    def personal_top_three(self):
        self.sorted_scores = sorted(self.scores,reverse = True)
        if len(self.sorted_scores) <= 3:
            return self.sorted_scores
        else:
            return self.sorted_scores[:3]
        
