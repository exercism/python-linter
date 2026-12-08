from collections import deque
BLACK = 'B'
WHITE = 'W'
NONE = ""
class Board:
    """Count territories of each player in a Go game

    Args:
        board (list[str]): A two-dimensional Go board
    """

    def __init__(self, board):
        self.board = board

    def territory(self, x, y):
        """Find the owner and the territories given a coordinate on
           the board

        Args:
            x (int): Column on the board
            y (int): Row on the board

        Returns:
            (str, set): A tuple, the first element being the owner
                        of that area.  One of "W", "B", "".  The
                        second being a set of coordinates, representing
                        the owner's territories.
        """
        if (0 > x or x >= len(self.board[0])) or (0 > y or y >= len(self.board)):
            raise ValueError('Invalid coordinate')
        if self.board[y][x] != ' ':
            return ("", set())
        dictionaries = [(0, 1), (0, -1), (-1, 0), (1, 0)]
        queue = deque()
        visited = set()
        queue.append((x, y))
        visited.add((x, y))
        while queue:
            x, y = queue.popleft()
            for dx, dy in dictionaries:
                vx = x + dx
                vy = y + dy
                if ((0 <= vx and vx < len(self.board[0])) and (0 <= vy and vy < len(self.board))) and not (vx, vy) in visited and self.board[vy][vx] == ' ':
                    nx = vx
                    ny = vy
                    queue.append((vx, vy))
                    visited.add((vx, vy))
        stone_owners = set()
        for x, y in visited:
            for dx, dy in dictionaries:
                vx, vy = x + dx, y + dy
                if 0 <= vx < len(self.board[0]) and 0 <= vy < len(self.board):
                    cell = self.board[vy][vx]
                    if cell in ('B', 'W'):
                        stone_owners.add(cell)
        if len(stone_owners) == 1:
            return (stone_owners.pop(), visited)
        else:
            return ("", visited)
    
    def territories(self):
        """Find the owners and the territories of the whole board

        Args:
            none

        Returns:
            dict(str, set): A dictionary whose key being the owner
                        , i.e. "W", "B", "".  The value being a set
                        of coordinates owned by the owner.
        """
        all_visited = set()
        # Initialize all possible owner keys with empty sets to prevent KeyErrors
        result = {BLACK: set(), WHITE: set(), NONE: set()}
        
        for x in range(len(self.board[0])):
            for y in range(len(self.board)):
                if not (x, y) in all_visited:
                    owner, visited = self.territory(x, y)
                    all_visited.update(visited)
                    result[owner].update(visited)
                    
        return result
