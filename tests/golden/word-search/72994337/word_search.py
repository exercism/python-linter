class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


class WordSearch:
    """Search a word grid in 8 directions."""

    # 8 个方向：(dx, dy)
    DIRECTIONS = [
        (1, 0), (-1, 0), (0, 1), (0, -1),
        (1, 1), (1, -1), (-1, 1), (-1, -1),
    ]

    def __init__(self, puzzle):
        self.grid = puzzle

    def search(self, word):
        """Return (start, end) Points for word, or None if not found."""
        rows = len(self.grid)
        cols = len(self.grid[0]) if rows else 0

        for y in range(rows):
            for x in range(cols):
                if self.grid[y][x] != word[0]:
                    continue
                for dx, dy in self.DIRECTIONS:
                    end = self._match(word, x, y, dx, dy, rows, cols)
                    if end is not None:
                        return (Point(x, y), Point(end[0], end[1]))
        return None

    def _match(self, word, x, y, dx, dy, rows, cols):
        """Try to match word starting at (x, y) in direction (dx, dy)."""
        ex = x + dx * (len(word) - 1)
        ey = y + dy * (len(word) - 1)
        if not (0 <= ex < cols and 0 <= ey < rows):
            return None
        for i, ch in enumerate(word):
            nx = x + dx * i
            ny = y + dy * i
            if self.grid[ny][nx] != ch:
                return None
        return (ex, ey)