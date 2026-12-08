class Queen:
    def __init__(self, row, column):
        self.row = row
        self.column = column
        self.err(row, column)
        d = set((row, column))
        # 横向
        d1_set = set([(row,x) for x in range(0,8)])
        d = d.union(d1_set)
        # 纵向
        d2_set = set([(x,column) for x in range(0,8)])
        d = d.union(d2_set)
        # 左上角到右下角
        b1 = column - row
        d3_set = set([(x,x+b1) for x in range(0,8) if((x+b1) in [0,1,2,3,4,5,6,7])])
        d = d.union(d3_set)

        # 左下角到右上角
        b2 = column + row
        d4_set = set([(x,(-1)*x+b2) for x in range(0,8) if(((-1)*x+b2) in [0,1,2,3,4,5,6,7])])
        d = d.union(d4_set)
        self.d = d


    def can_attack(self, another_queen):
        self.can_attack_err(self.row,self.column,another_queen.row, another_queen.column)
        another_queen_d = set([(another_queen.row, another_queen.column)])
        print(another_queen_d)
        if self.d.issuperset(another_queen_d):
            return True
        return False

    def err(self,row, column):
        if row < 0:
            raise ValueError("row not positive")
        if row not in [0,1,2,3,4,5,6,7]:
            raise ValueError("row not on board")
        if column < 0:
            raise ValueError("column not positive")
        if column not in [0,1,2,3,4,5,6,7]:
            raise ValueError("column not on board")
        
    def can_attack_err(self,row1, column1,row2, column2):
        if row1 == row2 and column1 == column2:
            raise ValueError("Invalid queen position: both queens in the same square")