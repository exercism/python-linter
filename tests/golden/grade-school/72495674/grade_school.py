class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade


class School:
    def __init__(self):
        self.students = []
        self.added_list = []

    def add_student(self, name, grade):
        for student in self.students:
            if student.name == name:
                self.added_list.append(False)
                return
        self.students.append(
            Student(name=name, grade=grade)
        )
        self.added_list.append(True)

    def roster(self):
        grades = sorted(list(set([
            student.grade
            for student in self.students
        ])))
        roster = []
        for grade in grades:
            roster += sorted(
                [student.name for student in self.students if student.grade == grade]
            )
        return roster

    def grade(self, grade_number):
        return sorted([
            student.name for student in self.students if student.grade == grade_number
        ])

    def added(self):
        return self.added_list
