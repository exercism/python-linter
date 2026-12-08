class HighScores:

    def __init__(self, scores ):
        self.scores = scores

    
    def __iter__(self):
        """ return scores """
        return iter(self.scores)

    def latest(self):
        """ return last element added to list """
        return self.scores[-1]

    def personal_best(self):
        """ return highest score """
        best = self.scores[0]
        for index, element in enumerate(self.scores):
            if index == 0:
                continue
            if element > best:
                best = element

        return best


    def personal_top_three(self):
        """ ordering top three """
        return sorted(self.scores, reverse=True)[:3]




    




