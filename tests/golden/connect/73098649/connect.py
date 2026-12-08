class ConnectGame:
    ADJACENTS = ((1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1))
    
    def __init__(self, board):        
        self.list_x = set()
        self.list_o = set()
        
        self.list_board = self.modify_board(board)
        self.height = len(self.list_board)
        self.width = len(self.list_board[0])
        
        points = [(coord_x, coord_y) for coord_x in range(self.width) for coord_y in range(self.height)]
        for point in points:
            if self.list_board[point[1]][point[0]] == "X":
                self.list_x.add(point)
            if self.list_board[point[1]][point[0]] == "O":
                self.list_o.add(point)
        
        
        self.winning_coordinate_o = self.height - 1 
        self.winning_coordinate_x = self.width - 1
        self.winner = ""
        
        check_list_o = []
        for i in range(self.width):
            if (i,0) in self.list_o:
                self.list_o.remove((i,0))
                check_list_o.append((i,0))
        
        while check_list_o:
            coord = check_list_o.pop()
            if coord[1] == self.winning_coordinate_o:
                self.winner = "O"
            for tuple in self.ADJACENTS:
                new_coordinate = (coord[0] + tuple[0], coord[1] + tuple[1])
                if new_coordinate in self.list_o:
                    check_list_o.append(new_coordinate)
                    self.list_o.remove(new_coordinate)
                    

        check_list_x = []
        for i in range(self.height):
            if (0,i) in self.list_x:
                self.list_x.remove((0,i))
                check_list_x.append((0,i))
        
        while check_list_x:
            coord = check_list_x.pop()
            if coord[0] == self.winning_coordinate_x:
                self.winner = "X"
            for tuple in self.ADJACENTS:
                new_coordinate = (coord[0] + tuple[0], coord[1] + tuple[1])
                if new_coordinate in self.list_x:
                    check_list_x.append(new_coordinate)
                    self.list_x.remove(new_coordinate)     
        
    def get_winner(self):
        """Returns the winner of the game."""
        return self.winner

        
    def modify_board(self, board):
        return [line.strip().split() for line in board.splitlines()]