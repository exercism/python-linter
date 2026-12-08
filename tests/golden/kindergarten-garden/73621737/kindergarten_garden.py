
class Garden:
    DEFAULT_STUDENTS = [
        "Alice", "Bob", "Charlie", "David",
        "Eve", "Fred", "Ginny", "Harriet",
        "Ileana", "Joseph", "Kincaid", "Larry"
    ]

    PLANT_NAMES = {
        "G": "Grass",
        "C": "Clover",
        "R": "Radishes",
        "V": "Violets"
    }

    def __init__(self, diagram, students=None):
        if students is None:
            students = self.DEFAULT_STUDENTS

        self.students = sorted(students)

        rows = diagram.splitlines()
        self.first_row = rows[0]
        self.second_row = rows[1]

    def plants(self, student):
        index = self.students.index(student)

        start = index * 2
        end = start + 2

        plant_codes = (
            self.first_row[start:end] +
            self.second_row[start:end]
        )

        return [
            self.PLANT_NAMES[code]
            for code in plant_codes
        ]
