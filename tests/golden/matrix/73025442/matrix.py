class Matrix:
    def __init__(self, matrix_string):
        self.matrix_string = matrix_string
        self.rows = []
        for line in self.matrix_string.splitlines():
            numbersc = line.split()
            numbers = []
            for i in numbersc:
                numbers.append(int(i))
            self.rows.append(numbers)

    def row(self, index):
        return self.rows[index - 1]

    def column(self, index):
        self.column = []
        for row in self.rows:
            self.column.append(row[index-1])
        return self.column