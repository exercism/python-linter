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
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0),
            (1, 1),
            (1, -1),
            (-1, 1),
            (-1, -1)
        ]

        for row in range(self.rows):
            for col in range(len(self.puzzle[row])):

                for dx, dy in directions:
                    found = True

                    for i, char in enumerate(word):
                        new_row = row + dy * i
                        new_col = col + dx * i

                        if (
                            new_row < 0
                            or new_row >= self.rows
                            or new_col < 0
                            or new_col >= len(self.puzzle[new_row])
                        ):
                            found = False
                            break

                        if self.puzzle[new_row][new_col] != char:
                            found = False
                            break

                    if found:
                        end_col = col + dx * (len(word) - 1)
                        end_row = row + dy * (len(word) - 1)

                        return (
                            Point(col, row),
                            Point(end_col, end_row)
                        )

        return None