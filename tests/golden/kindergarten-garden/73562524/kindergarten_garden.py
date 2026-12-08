DEFAULT_STUDENTS = [
    "Alice", "Bob", "Charlie", "David",
    "Eve", "Fred", "Ginny", "Harriet",
    "Ileana", "Joseph", "Kincaid", "Larry",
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
        idx = self.students.index(student) * 2
        cups = self.rows[0][idx : idx + 2] + self.rows[1][idx : idx + 2]
        return [PLANTS[cup] for cup in cups]
