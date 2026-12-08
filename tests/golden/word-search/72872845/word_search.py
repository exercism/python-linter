class Point:
    def __init__(self, x=None, y=None):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


class WordSearch:
    def __init__(self, puzzle):
        self.puzzle = puzzle

    def search(self, word):
        results = [None,None,None]
        for idx,row in enumerate(self.puzzle):
            if word[0] in row:
                results = [self.search_horizontal(idx,word),self.search_vertical(idx,word),self.search_diagonal(idx,word)]
                for result in results:
                    if result != (Point(),Point()):
                        return result
        return None

    def search_vertical(self,x,word):
        row = self.puzzle[x]
        if len(row) < len(word):
            return (Point(),Point())
        for y,c in enumerate(row):
            if c == word[0]:
                if len(row[:y+1])>= len(word) and "".join(reversed(row[y+1-len(word):y+1])) == word:
                    return (Point(y,x),Point(y+1-len(word),x))
                if len(row[y:])>= len(word) and row[y:y+len(word)] == word:
                    return (Point(y,x),Point(y+len(word)-1,x))
        return (Point(),Point())

    def search_horizontal(self, x, word):
        row = self.puzzle[x]
        if x+1 < len(word) and len(self.puzzle)-x < len(word):
            return (Point(),Point())
        for y,c in enumerate(row):
            if c == word[0]:
                if x+1 >= len(word) and "".join(self.puzzle[x-k][y] for k in range(len(word)))==word:
                    return (Point(y,x),Point(y,x-len(word)+1))
                if len(self.puzzle)-x >= len(word) and "".join(self.puzzle[x+k][y] for k in range(len(word)))==word:
                    return (Point(y,x),Point(y,x+len(word)-1))
        return (Point(),Point())

        
    def search_diagonal(self, x, word):
        row = self.puzzle[x]
        if len(row) < len(word) and x+1 < len(word) and len(self.puzzle)-x < len(word):
            return (Point(),Point())
        for y,c in enumerate(row):
            if c == word[0]:
                if x+1 >= len(word):
                    if len(row[:y+1])>= len(word) and "".join(self.puzzle[x-k][y-k] for k in range(len(word))) == word:
                        return (Point(y,x),Point(y+1-len(word),x+1-len(word)))
                    if len(row[y:])>= len(word) and "".join(self.puzzle[x-k][y+k] for k in range(len(word))) == word:
                        return (Point(y,x),Point(y+len(word)-1,x+1-len(word)))
                if len(self.puzzle)-x >= len(word):
                    if len(row[:y+1])>= len(word) and "".join(self.puzzle[x+k][y-k] for k in range(len(word))) == word:
                        return (Point(y,x),Point(y+1-len(word),x-1+len(word)))
                    if len(row[y:])>= len(word) and "".join(self.puzzle[x+k][y+k] for k in range(len(word))) == word:
                        return (Point(y,x),Point(y+len(word)-1,x-1+len(word)))
        return (Point(),Point())
