from collections import deque


class ConnectGame:
    DIRECTIONS = [
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 1),
        (1, -1),
        (1, 0),
    ]

    def __init__(self, board):
        self.grid = [
            [cell for cell in line.replace(" ", "")]
            for line in board.strip().splitlines()
            if line.strip()
        ]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0]) if self.rows > 0 else 0

    def _has_path(self, player, start_cells, is_goal):
        queue = deque()
        visited = set()

        for r, c in start_cells:
            if 0 <= r < self.rows and 0 <= c < self.cols and self.grid[r][c] == player:
                queue.append((r, c))
                visited.add((r, c))

        while queue:
            r, c = queue.popleft()
            if is_goal(r, c):
                return True

            for dr, dc in self.DIRECTIONS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < self.rows
                    and 0 <= nc < self.cols
                    and (nr, nc) not in visited
                    and self.grid[nr][nc] == player
                ):
                    visited.add((nr, nc))
                    queue.append((nr, nc))

        return False

    def get_winner(self):
        if self.rows == 0 or self.cols == 0:
            return ""

        o_starts = [(0, c) for c in range(self.cols)]
        if self._has_path("O", o_starts, lambda r, c: r == self.rows - 1):
            return "O"

        x_starts = [(r, 0) for r in range(self.rows)]
        if self._has_path("X", x_starts, lambda r, c: c == self.cols - 1):
            return "X"

        return ""