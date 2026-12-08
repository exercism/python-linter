class Queen:
    def __init__(self, row, column):
        self.row = row
        self.column = column
        if self.row < 0:
            raise ValueError("row not positive")

        if self.row > 7:
            raise ValueError("row not on board")

        if self.column < 0:
            raise ValueError("column not positive")

        if self.column > 7:
            raise ValueError("column not on board")

    def can_attack(self, another_queen):
        main_queen = (self.row, self.column)
        self.another_queen = (another_queen.row, another_queen.column)
        main_queen_diff = main_queen[1] - main_queen[0]
        another_queen_diff = self.another_queen[1] - self.another_queen[0]
        if main_queen == self.another_queen:
            raise ValueError("Invalid queen position: both queens in the same square")
        if main_queen[0] == self.another_queen[0] or main_queen[1] == self.another_queen[1]:
            return True
        if main_queen[0] == main_queen[1]:
            return True

        if main_queen_diff == another_queen_diff:
            return True
        if main_queen_diff != another_queen_diff:
            return False

        
