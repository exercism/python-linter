class Garden:
    students_list=["Alice", "Bob", "Charlie", "David", "Eve", "Fred", "Ginny", "Harriet",                        "Ileana", "Joseph", "Kincaid", "Larry"]
    plant_abbrevation={"G":"Grass",
                      "C":"Clover",
                      "R":"Radishes",
                      "V":"Violets"}
    def __init__(self, diagram, students=students_list):
        self.diagram=diagram
        self.students=sorted(students)    

    def plants(self, student):
        row1, row2 = self.diagram.split("\n")
        i = self.students.index(student)
        cups = row1[2*i : 2*i + 2] + row2[2*i : 2*i + 2]
        return [self.plant_abbrevation[c] for c in cups]
                
