

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return (
            isinstance(other, Point)
            and self.x == other.x
            and self.y == other.y
        )


class WordSearch:
    def __init__(self, puzzle):
        self.puzzle = puzzle
        self.rows = len(puzzle)
        self.cols = len(puzzle[0]) if self.rows > 0 else 0

    def search(self, word):

        if not word:
            return None

        directions = [
            (0, 1),    # Right
            (0, -1),   # Left
            (1, 0),    # Down
            (-1, 0),   # Up
            (1, 1),    # Down-right
            (-1, -1),  # Up-left
            (1, -1),   # Down-left
            (-1, 1)    # Up-right
        ]

        for y in range(self.rows):
            for x in range(self.cols):

                if self.puzzle[y][x] == word[0]:

                    for dx, dy in directions:

                        end_x = x + (len(word) - 1) * dx
                        end_y = y + (len(word) - 1) * dy

                        if (0 <= end_x < self.cols and
                            0 <= end_y < self.rows):

                            found = True

                            for i in range(len(word)):
                                new_x = x + i * dx
                                new_y = y + i * dy

                                if self.puzzle[new_y][new_x] != word[i]:
                                    found = False
                                    break

                            if found:
                                return (
                                    Point(x, y),
                                    Point(end_x, end_y)
                                )

        return None
