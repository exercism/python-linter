
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y


class WordSearch:
    def __init__(self, puzzle):
        self.puzzle = puzzle
        self.rows = len(puzzle)
        self.cols = len(puzzle[0]) if puzzle else 0

    def search(self, word):
        if not word:
            return None

        directions = [
            (0, 1),    # Left to right
            (0, -1),   # Right to left
            (1, 0),    # Top to bottom
            (-1, 0),   # Bottom to top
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

                    if not (0 <= end_row < self.rows):
                        continue

                    if not (0 <= end_col < self.cols):
                        continue

                    found = True

                    for index in range(len(word)):
                        check_row = row + index * dx
                        check_col = col + index * dy

                        if self.puzzle[check_row][check_col] != word[index]:
                            found = False
                            break

                    if found:
                        return (
                            Point(col, row),
                            Point(end_col, end_row)
                        )

        return None
