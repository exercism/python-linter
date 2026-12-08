import heapq

class HighScores:
    def __init__(self, scores):
        self.scores = scores
        return None

    def latest(self):
        try: 
            return self.scores[-1]
        except IndexError: 
            print("Empty list")
            return None
        
    def personal_best(self):
        try: 
            return max(self.scores)
        except LookupError:
            print("Lookup failed")
            return None

    def personal_top_three(self):

        try:
            top_three = heapq.nlargest(3, self.scores)
            return top_three

        except LookupError:
            print("This one failed yeah idk")
            return None
        


        
