class HighScores:
    def __init__(self, scores):
        self.scores = list(scores)
        self.sort_scores = sorted(self.scores)
        print(self.sort_scores)

    # 分数表
    def scores(self):
        return self.scores
    
    # 最高分
    def personal_best(self):
        return self.sort_scores[-1]

    # 最后输入
    def latest(self):
        return self.scores[-1]

    # 最高分的三个
    def personal_top_three(self):
        s = self.sort_scores[-3:]
        s.reverse()
        return s