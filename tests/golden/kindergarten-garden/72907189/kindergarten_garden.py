"""Determine which plants belong to each student in a kindergarten garden."""
default_names = [
    "Alice", "Bob", "Charlie", "David", "Eve", "Fred",
    "Ginny", "Harriet", "Ileana", "Joseph", "Kincaid", "Larry"
]
plant_names = {
    "G": "Grass", "C": "Clover", "R": "Radishes", "V": "Violets"
}

class Garden:  # pylint: disable=too-few-publicmethods ""
    """Represent a kindergarten garden and its student assignments."""
    def __init__(self, diagram, students=None):
        """Create a garden from a planting diagram and a list of students."""
        self.school_garden = diagram.splitlines()
        if students:
            self.students = sorted(students)
        else:
            self.students = default_names
        
    def plants(self, student):
        """Return the plants assigned to the specified student."""
        first_plant = self.students.index(student) * 2
        result = []
        for garden_row in self.school_garden:
            for index in range(first_plant, first_plant + 2):
                result.append(plant_names[garden_row[index]])
        return result
            