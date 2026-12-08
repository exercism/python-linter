from collections import deque

HEX_DIRECTIONS = (
    (-1, 0), (-1, 1),   # Top-left, Top-right
    (0, -1),  (0, 1),   # Left, Right
    (1, -1),  (1, 0),   # Bottom-left, Bottom-right
)


class ConnectGame:
    def __init__(self, board):
        self.grid = [line.split() for line in board.strip().splitlines()]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0]) if self.rows else 0

    def get_winner(self):
        if self._has_path("O"):
            return "O"
        if self._has_path("X"):
            return "X"
        return ""

    def _has_path(self, player):
        if not self.grid:
            return False

        if player == "O":
            starts = [(0, c) for c in range(self.cols) if self.grid[0][c] == "O"]
            is_goal = lambda r, c: r == self.rows - 1
        else:
            starts = [(r, 0) for r in range(self.rows) if self.grid[r][0] == "X"]
            is_goal = lambda r, c: c == self.cols - 1

        queue = deque(starts)
        visited = set(starts)

        while queue:
            r, c = queue.popleft()
            if is_goal(r, c):
                return True

            for dr, dc in HEX_DIRECTIONS:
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
