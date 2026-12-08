class School:
    def __init__(self):
        self.students = {}
        self.has_added = []

    def add_student(self, name, grade):
        if any(name in students for students in self.students.values()):
            self.has_added.append(False)
            return

        if grade not in self.students:
            self.students[grade] = []

        self.students[grade].append(name)
        self.has_added.append(True)
        return (self.students, self.has_added)

    def roster(self):
        keys = sorted(list(self.students))
        self.names = []
        for i in range(len(keys)):
            names_grade = sorted(self.students[keys[i]])
            self.names.extend(names_grade) 
        return self.names

    def grade(self, grade_number):
        return (sorted(self.students.get(grade_number, [])))

    def added(self):
        return self.has_added
