
class CustomSet:
    def __init__(self, elements=None):
        self.elements = []
        if elements:
            for element in elements:
                self.add(element)

    def isempty(self):
        return len(self.elements) == 0

    def __contains__(self, element):
        return element in self.elements

    def issubset(self, other):
        return all(element in other.elements for element in self.elements)

    def isdisjoint(self, other):
        return all(element not in other.elements for element in self.elements)

    def __eq__(self, other):
        return self.issubset(other) and other.issubset(self)

    def add(self, element):
        if element not in self.elements:
            self.elements.append(element)
        return self

    def intersection(self, other):
        return CustomSet(
            element for element in self.elements
            if element in other.elements
        )

    def __sub__(self, other):
        return CustomSet(
            element for element in self.elements
            if element not in other.elements
        )

    def __add__(self, other):
        return CustomSet(self.elements + other.elements)
