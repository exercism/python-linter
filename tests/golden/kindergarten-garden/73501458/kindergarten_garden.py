DEFAULT_STUDENTS = [
    "Alice",
    "Bob",
    "Charlie",
    "David",
    "Eve",
    "Fred",
    "Ginny",
    "Harriet",
    "Ileana",
    "Joseph",
    "Kincaid",
    "Larry",
]

PLANTS = {
    "G": "Grass",
    "C": "Clover",
    "R": "Radishes",
    "V": "Violets",
}


class Garden:
    def __init__(self, diagram, students=DEFAULT_STUDENTS):
        self.rows = diagram.splitlines()
        self.students = sorted(students)

    def plants(self, student):
        idx = self.students.index(student)
        start = idx * 2
        return [
            PLANTS[code]
            for row in self.rows
            for code in row[start : start + 2]
        ]