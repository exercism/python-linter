class Queen:
    def __init__(self, row, column):
        if self.check_invalid(row, column):
            return
        self.hori = column
        self.vert = row
        print("init: ",column, row)

    def check_invalid(self,row, column):
        # if the row parameter is negative
        if row < 0:
            raise ValueError("row not positive")

        # if the row parameter is not on the defined board
        if row >= 8:
            raise ValueError("row not on board")

        # if the column parameter is negative
        if column <= 0:
            raise ValueError("column not positive")

        # if the column parameter is not on the defined board
        if column >= 8:
            raise ValueError("column not on board")
        return 0

    def can_attack(self, another_queen):
        # if both the queens are on the same location
        if (another_queen.hori,another_queen.vert) == (self.hori,self.vert):
            raise ValueError("Invalid queen position: both queens in the same square")
        queen_eye = []
        for right_1 in range(0,8):
            if right_1 != self.hori:
                queen_eye.append((right_1,self.vert))
        for up_1 in range(0,8):
            if up_1 != self.vert:
                queen_eye.append((self.hori,up_1))
        start_diag_hori = self.hori
        start_diag_vert = self.vert
        while start_diag_hori and start_diag_vert:
            start_diag_hori -= 1
            start_diag_vert -= 1
            print(start_diag_hori,start_diag_vert)
        while start_diag_hori < 8 and start_diag_vert < 8:
            queen_eye.append((start_diag_hori,start_diag_vert))
            start_diag_hori += 1
            start_diag_vert += 1
        start_diag_hori = self.hori
        start_diag_vert = self.vert
        while start_diag_hori and start_diag_vert:
            start_diag_hori -= 1
            start_diag_vert += 1
        while start_diag_hori < 8 and start_diag_vert > -1:
            queen_eye.append((start_diag_hori,start_diag_vert))
            start_diag_hori += 1
            start_diag_vert -= 1
        print(queen_eye)
        target = (another_queen.hori, another_queen.vert)
        for check in queen_eye:
            if check == target:
                return True
        return False


