
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return isinstance(other, Point) and self.x == other.x and self.y == other.y


class WordSearch:
    def __init__(self, puzzle):
        self.puzzle = puzzle

    def search(self, word):
        rows = len(self.puzzle)

        if rows == 0 or not word:
            return None

        cols = len(self.puzzle[0])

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

        for y in range(rows):
            for x in range(cols):

                for dx, dy in directions:

                    end_x = x + (len(word) - 1) * dx
                    end_y = y + (len(word) - 1) * dy

                    if not (0 <= end_x < cols and 0 <= end_y < rows):
                        continue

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
