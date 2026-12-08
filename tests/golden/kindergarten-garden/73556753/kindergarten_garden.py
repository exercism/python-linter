LETTERS_TO_PLANTS = {"G": "Grass", "C": "Clover", "R": "Radishes", "V": "Violets"}
DEFAULT_STUDENTS = ["Alice", "Bob", "Charlie", "David", "Eve", "Fred", "Ginny", "Harriet", "Ileana", 
                        "Joseph", "Kincaid", "Larry"]
class Garden:

    def __init__(self, diagram, students=DEFAULT_STUDENTS):
        self.lines = diagram.splitlines()
        plants_per_student_in_row = 2
        self.students_to_plants = {}
        for index, student in enumerate(sorted(students)):
            self.students_to_plants[student] = []
            for line in self.lines:
                new_plants = [LETTERS_TO_PLANTS[letter] for letter in line[2*index:2*index+plants_per_student_in_row]]
                self.students_to_plants[student].extend(new_plants)
                        
    def plants(self, student):
        if student in self.students_to_plants:
            return self.students_to_plants[student]
        else:
            raise ValueError("student is not found")
        
    
