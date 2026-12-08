class HighScores:
    def __init__(self, scores):
        self.scores = scores
        
    def personal_best(self):
        top_scores=self.scores[0]
        for i in self.scores:
            if i > top_scores:
                top_scores = i
        return top_scores
    def latest(self):
        latest=self.scores[-1]
        return latest
    def personal_top_three(self):
        top=[]
        for i in sorted(self.scores,reverse=True):
            top.append(i)
        return top[:3]
             
                
            
