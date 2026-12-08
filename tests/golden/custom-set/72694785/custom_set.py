class CustomSet:
    def __init__(self, elements=[]):
        self.elements = []
        for element in elements:
            self.add(element)

    def isempty(self):
        return len(self.elements) == 0

    def __contains__(self, element):
        return element in self.elements

    def issubset(self, other):
        for element in self.elements:
            if not other.__contains__(element):
                return False
        return True

    def isdisjoint(self, other):
        for element in self.elements:
            if other.__contains__(element):
                return False
        return True

    def __eq__(self, other):
        if len(self.elements) != len(other.elements):
            return False
        return self.issubset(other)

    def add(self, element):
        try:
            self.elements.index(element)
        except ValueError:
            self.elements.append(element)

    def remove(self, element):
        try:
            self.elements.remove(element)
        except ValueError:
            pass    

    def intersection(self, other):
        intersect = CustomSet()
        for element in self.elements:
            if other.__contains__(element):
                intersect.add(element)
        return intersect

    def __sub__(self, other):
        difference = CustomSet(self.elements)
        for element in other.elements:
            difference.remove(element)
        return difference

    def __add__(self, other):
        addition =  CustomSet(self.elements)
        for element in other.elements:
            addition.add(element)
        return addition
