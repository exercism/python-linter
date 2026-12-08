
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return isinstance(other, Point) and self.x == other.x and self.y == other.y


class WordSearch:
    def __init__(self, puzzle):
        self.puzzle = puzzle
        self.rows = len(puzzle)
        self.cols = len(puzzle[0]) if puzzle else 0

    def search(self, word):

        directions = [
            (0, 1),    # Right
            (0, -1),   # Left
            (1, 0),    # Down
            (-1, 0),   # Up
            (1, 1),    # Diagonal down-right
            (1, -1),   # Diagonal down-left
            (-1, 1),   # Diagonal up-right
            (-1, -1)   # Diagonal up-left
        ]

        for row in range(self.rows):
            for col in range(self.cols):

                if self.puzzle[row][col] != word[0]:
                    continue

                for dx, dy in directions:

                    end_row = row + (len(word) - 1) * dx
                    end_col = col + (len(word) - 1) * dy

                    if not (0 <= end_row < self.rows and
                            0 <= end_col < self.cols):
                        continue

                    found = True

                    for k in range(len(word)):
                        r = row + k * dx
                        c = col + k * dy

                        if self.puzzle[r][c] != word[k]:
                            found = False
                            break

                    if found:
                        return (
                            Point(col, row),
                            Point(end_col, end_row)
                        )

        return None
