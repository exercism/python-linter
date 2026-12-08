"""
determine familiar distance between 2 persons.
Based on a provided familytree of parent - child relations
"""

class Person:
    def __init__(self, name):
        self.name = name
        self.children = dict()
        self.parents = dict()
        self.siblings = dict()

class RelativeDistance:

    def __init__(self, family_tree):
        self.persons = dict()
        # build the data structure
        for parent_name, children in family_tree.items():
            if not parent_name in self.persons:
                self.persons[parent_name] = Person(parent_name)
            for child_name in children:
                if not child_name in self.persons:
                    self.persons[child_name] = Person(child_name)
                self.persons[parent_name].children[child_name] = self.persons[child_name]
                self.persons[child_name].parents[parent_name] = self.persons[parent_name]
        # register the sibling relations.
        for person in self.persons.values():
            for parent in person.parents.values():
                for child in parent.children.values():
                    if child.name != person.name:
                        person.siblings[child.name] = child

    def _lineage(self, person_name):
        lineage = dict()
        for parent in self.persons[person_name].parents:
            lineage[parent] = 1
            forefathers = self._lineage(parent)
            for elder, distance in forefathers.items():
                lineage[elder] = distance + 1
        return lineage


    def degree_of_separation(self, person_a, person_b):
        if not person_a in self.persons:
            raise ValueError("Person A not in family tree.")
        if not person_b in self.persons:
            raise ValueError("Person B not in family tree.")
        lineage_a = self._lineage(person_a)
        if person_b in lineage_a:
            return lineage_a[person_b]
        lineage_b = self._lineage(person_b)
        if person_a in lineage_b:  #this search for person_a is the luca
            return lineage_b[person_a]
        found_separation = 2 * len(self.persons) + 1
        for person in lineage_a:
            if person in lineage_b:
                separation = lineage_a[person] + lineage_b[person] - 1
                if separation < found_separation:
                    found_separation = separation
        if found_separation == 2 * len(self.persons) + 1:
            raise ValueError("No connection between person A and person B.")
        return found_separation
