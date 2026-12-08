class Garden:
    def __init__(self, diagram, students=[
        "Alice", "Bob", "Charlie", "David",
        "Eve", "Fred", "Ginny", "Harriet",
        "Ileana", "Joseph", "Kincaid", "Larry"
    ]):
        self.students = sorted(students)
        self.rows = diagram.splitlines()

        self.plants_list = {
            "G": "Grass",
            "C": "Clover",
            "R": "Radishes",
            "V": "Violets"
        }

    def plants(self, student):
        index = self.students.index(student) * 2

        result = []

        for row in self.rows:
            result.append(self.plants_list[row[index]])
            result.append(self.plants_list[row[index + 1]])

        return result
