class School:
    def __init__(self):
        self.students = {}
        self.results = []
        
    def add_student(self, name, grade):
        if name not in self.students: 
            self.students[name] = grade
            self.results.append(True)
        else:
            self.results.append(False)
        
    def roster(self):
        student_list = []
        for name, grade in self.students.items():
            student_list.append((grade, name))
        student_list.sort()
        names = []
        for grade, name in student_list: 
            names.append(name)
        return names
        
    def grade(self, grade_number):
        year = []
        for name in self.students: 
            if self.students[name] == grade_number:
                year.append(name)
        return sorted(year)

    def added(self):
        return self.results
        
