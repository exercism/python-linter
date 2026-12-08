
class ConnectGame:
    def __init__(self, board):
        if isinstance(board, str):
            self.board = [
                list(line.strip().replace(" ", ""))
                for line in board.splitlines()
                if line.strip()
            ]
        else:
            self.board = [
                list(row.replace(" ", "")) if isinstance(row, str) else list(row)
                for row in board
            ]

        self.rows = len(self.board)
        self.cols = max((len(row) for row in self.board), default=0)

    def get_winner(self):
        if self._has_connection("O"):
            return "O"

        if self._has_connection("X"):
            return "X"

        return ""

    def _has_connection(self, player):
        if not self.board:
            return False

        visited = set()
        stack = []

        # O connects top to bottom
        if player == "O":
            for col in range(len(self.board[0])):
                if self.board[0][col] == player:
                    stack.append((0, col))

        # X connects left to right
        else:
            for row in range(self.rows):
                if self.board[row] and self.board[row][0] == player:
                    stack.append((row, 0))

        # Neighbours in a hexagonal grid
        directions = [
            (-1, 0),
            (-1, 1),
            (0, -1),
            (0, 1),
            (1, -1),
            (1, 0)
        ]

        while stack:
            row, col = stack.pop()

            if (row, col) in visited:
                continue

            visited.add((row, col))

            if player == "O" and row == self.rows - 1:
                return True

            if player == "X" and col == len(self.board[row]) - 1:
                return True

            for dr, dc in directions:
                nr = row + dr
                nc = col + dc

                if (
                    0 <= nr < self.rows
                    and 0 <= nc < len(self.board[nr])
                    and (nr, nc) not in visited
                    and self.board[nr][nc] == player
                ):
                    stack.append((nr, nc))

        return False
