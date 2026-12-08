from collections import deque

WHITE = "W"
BLACK = "B"
NONE = ""


class Board:
    """Count territories of each player in a Go game

    Args:
        board (list[str]): A two-dimensional Go board
    """

    def __init__(self, board):
        self.board = board
        self.height = len(board)
        self.width = len(board[0]) if self.height > 0 else 0

    def territory(self, x, y):
        """Find the owner and the territories given a coordinate on
        the board

        Args:
            x (int): Column on the board
            y (int): Row on the board

        Returns:
            (str, set): A tuple, the first element being the owner
                of that area. One of "W", "B", "". The
                second being a set of coordinates, representing
                the owner's territories.
        """
        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError("Invalid coordinate")

        if self.board[y][x] != " ":
            return NONE, set()

        visited = set()
        region = set()
        border_stones = set()
        queue = deque([(x, y)])
        visited.add((x, y))

        while queue:
            cx, cy = queue.popleft()
            region.add((cx, cy))

            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = cx + dx, cy + dy
                if not (0 <= nx < self.width and 0 <= ny < self.height):
                    continue
                cell = self.board[ny][nx]
                if cell == " ":
                    if (nx, ny) not in visited:
                        visited.add((nx, ny))
                        queue.append((nx, ny))
                elif cell in (WHITE, BLACK):
                    border_stones.add(cell)

        if len(border_stones) == 1:
            owner = next(iter(border_stones))
            return owner, region

        return NONE, region

    def territories(self):
        """Find the owners and the territories of the whole board

        Args:
            none

        Returns:
            dict(str, set): A dictionary whose key being the owner
                , i.e. "W", "B", "". The value being a set
                of coordinates owned by the owner.
        """
        result = {WHITE: set(), BLACK: set(), NONE: set()}
        seen_empty = set()

        for y in range(self.height):
            for x in range(self.width):
                if self.board[y][x] != " ":
                    continue
                if (x, y) in seen_empty:
                    continue

                visited = set()
                region = set()
                border_stones = set()
                queue = deque([(x, y)])
                visited.add((x, y))

                while queue:
                    cx, cy = queue.popleft()
                    region.add((cx, cy))

                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = cx + dx, cy + dy
                        if not (0 <= nx < self.width and 0 <= ny < self.height):
                            continue
                        cell = self.board[ny][nx]
                        if cell == " ":
                            if (nx, ny) not in visited:
                                visited.add((nx, ny))
                                queue.append((nx, ny))
                        elif cell in (WHITE, BLACK):
                            border_stones.add(cell)

                seen_empty.update(region)

                if len(border_stones) == 1:
                    owner = next(iter(border_stones))
                    result[owner].update(region)
                else:
                    result[NONE].update(region)

        return result