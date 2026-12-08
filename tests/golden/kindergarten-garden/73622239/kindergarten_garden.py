
class Garden:
    def __init__(self, diagram, students=None):
        if students is None:
            students = [
                "Alice", "Bob", "Charlie", "David",
                "Eve", "Fred", "Ginny", "Harriet",
                "Ileana", "Joseph", "Kincaid", "Larry"
            ]

        self.students = sorted(students)
        self.rows = diagram.splitlines()

        self.plant_names = {
            "G": "Grass",
            "C": "Clover",
            "R": "Radishes",
            "V": "Violets"
        }

    def plants(self, student):
        index = self.students.index(student)

        start = index * 2
        end = start + 2

        cups = self.rows[0][start:end] + self.rows[1][start:end]

        return [self.plant_names[plant] for plant in cups]
