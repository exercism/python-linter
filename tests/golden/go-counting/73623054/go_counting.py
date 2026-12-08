
BLACK = "B"
WHITE = "W"
NONE = ""


class Board:
    """Count territories of each player in a Go game."""

    def __init__(self, board):
        self.board = board
        self.height = len(board)
        self.width = len(board[0]) if board else 0

    def territory(self, x, y):
        """Find the owner and territory containing a coordinate."""

        if (
            x < 0 or y < 0
            or y >= self.height
            or x >= self.width
        ):
            raise ValueError("Invalid coordinate")

        if self.board[y][x] != " ":
            return NONE, set()

        territory = set()
        visited = set()
        stack = [(x, y)]
        bordering_colors = set()

        while stack:
            cx, cy = stack.pop()

            if (cx, cy) in visited:
                continue

            visited.add((cx, cy))
            cell = self.board[cy][cx]

            if cell == " ":
                territory.add((cx, cy))

                neighbors = [
                    (cx - 1, cy),
                    (cx + 1, cy),
                    (cx, cy - 1),
                    (cx, cy + 1),
                ]

                for nx, ny in neighbors:
                    if (
                        0 <= nx < self.width
                        and 0 <= ny < self.height
                        and (nx, ny) not in visited
                    ):
                        stack.append((nx, ny))

            elif cell in (BLACK, WHITE):
                bordering_colors.add(cell)

        if len(bordering_colors) == 1:
            owner = bordering_colors.pop()
        else:
            owner = NONE

        return owner, territory

    def territories(self):
        """Find all territories on the board."""

        result = {
            BLACK: set(),
            WHITE: set(),
            NONE: set()
        }

        visited = set()

        for y in range(self.height):
            for x in range(self.width):

                if self.board[y][x] != " " or (x, y) in visited:
                    continue

                owner, territory = self.territory(x, y)

                result[owner].update(territory)
                visited.update(territory)

        return result
