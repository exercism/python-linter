class Matrix:
    def __init__(self, matrix_string):
        self.matrix_string = matrix_string
        self.matrix_list = matrix_string.split('\n')
        self.rows = []
        for line in self.matrix_list:
            self.rows.append([int(x) for x in line.split()])

    def row(self, index):
        return self.rows[index-1]

    def column(self, index):
        self.column = []
        for row in self.rows:
            self.column.append(row[index-1])

        return self.column