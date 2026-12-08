class School:
    
    def __init__(self):
        self.rosters = {}
        self.roster_list = []
        self.if_added = []

    def add_student(self, name, grade):
        if name in self.roster_list:
                self.if_added.append(False)
        else:
            if grade not in self.rosters.keys():
                self.rosters[grade] = []

            self.rosters[grade].append(name)
            self.if_added.append(True)
            self.roster_list.append(name)  
        
        return

    def roster(self):
        roster_list2 = []
    
        for grade in sorted(self.rosters):
            roster_list2.extend(sorted(self.rosters[grade]))
    
        return roster_list2

    def grade(self, grade_number):
        if grade_number not in self.rosters:
            return []
        return list(sorted(self.rosters[grade_number]))

    def added(self):
        return self.if_added
