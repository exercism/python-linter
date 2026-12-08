PLANTS ={
    'G': 'Grass',
    'C': 'Clover',
    'R' : 'Radishes',
    'V': 'Violets' 
}

class Garden:
    def __init__(self, diagram, students=None):
        self.diagram = diagram.split('\n')
        if students:
            self.student_list = sorted(students)
        else:
            self.student_list = ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Fred', 'Ginny', 'Harriet', 'Ileana', 'Joseph', 'Kincaid', 'Larry']

    def plants(self, student):
        self.student = student
        student_index = self.student_list.index(self.student) #index 0,1 => 학생 0 #index 2,3 =>학생1 #index 4,5 =>학생2
    
        return [PLANTS[item] for item in [self.diagram[i][2*student_index+j] for i in range(2) for j in range(2)] ]    
"""
Alice, Bob, Charlie, David, Eve, Fred, Ginny, Harriet, Ileana, Joseph, Kincaid, Larry

식물	  그림 표기
Grass	G
Clover	C
Radish	R
Violet	V
"""