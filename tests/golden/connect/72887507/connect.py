import inspect    
from collections import deque

class ConnectGame:
    def __init__(self, board):
        self.board = board

    def get_winner(self):
        raw_board = inspect.cleandoc(self.board).splitlines()
        
        if not raw_board or not raw_board[0].strip():
            return ""
            
        cleaned_board = [line.strip().split(" ") for line in raw_board]
        
        if len(cleaned_board) == 1 and len(cleaned_board[0]) == 1:
            return cleaned_board[0][0] if cleaned_board[0][0] in ["X", "O"] else ""

        self.processed_board = cleaned_board
        self.rows = len(cleaned_board)
        self.cols = len(cleaned_board[0]) if self.rows > 0 else 0

        if self.check_win_path("X", orientation="left_to_right"):
            return "X"
        if self.check_win_path("O", orientation="top_to_bottom"):
            return "O"
        return ""


    def get_neighbors(self, r, c):
        directions = [
            (0, -1), (0, 1),   # Left, Right
            (-1, 0), (1, 0),   # Top-left, Bottom-right
            (-1, 1), (1, -1)   # Top-right, Bottom-left
        ]
        neighbors = []
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                neighbors.append((nr, nc))
        return neighbors

    def check_win_path(self, player, orientation):
        """Uses BFS to see if a player has a connected path from side to side."""
        queue = deque()
        visited = set()

        if orientation == "left_to_right":
            for r in range(self.rows):
                if self.processed_board[r][0] == player:
                    queue.append((r, 0))
                    visited.add((r, 0))
        else:
            for c in range(self.cols):
                if self.processed_board[0][c] == player:
                    queue.append((0, c))
                    visited.add((0, c))

        while queue:
            r, c = queue.popleft()

            if orientation == "left_to_right" and c == self.cols - 1:
                return True
            if orientation == "top_to_bottom" and r == self.rows - 1:
                return True

            for nr, nc in self.get_neighbors(r, c):
                if (nr, nc) not in visited and self.processed_board[nr][nc] == player:
                    visited.add((nr, nc))
                    queue.append((nr, nc))

        return False
    
        
