
class Garden:
    def __init__(self, diagram, students=[
        "Alice", "Bob", "Charlie", "David",
        "Eve", "Fred", "Ginny", "Harriet",
        "Ileana", "Joseph", "Kincaid", "Larry"
    ]):
        self.students = sorted(students)
        self.rows = diagram.split("\n")

        self.plants_dict = {
        "G": "Grass",
        "C": "Clover",
        "R": "Radishes",
        "V": "Violets"
    }
    def plants(self, student):
        index = self.students.index(student)

        start = index * 2
        end = start + 2

        plants = self.rows[0][start:end] + self.rows[1][start:end]

        return [self.plants_dict[plant] for plant in plants]
