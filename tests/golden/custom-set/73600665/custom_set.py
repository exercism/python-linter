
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
        return all(element in other for element in self.elements)

    def isdisjoint(self, other):
        return all(element not in other for element in self.elements)

    def __eq__(self, other):
        if not isinstance(other, CustomSet):
            return NotImplemented

        return (
            self.issubset(other)
            and other.issubset(self)
        )

    def add(self, element):
        if element not in self.elements:
            self.elements.append(element)

    def intersection(self, other):
        result = CustomSet()

        for element in self.elements:
            if element in other:
                result.add(element)

        return result

    def __sub__(self, other):
        result = CustomSet()

        for element in self.elements:
            if element not in other:
                result.add(element)

        return result

    def __add__(self, other):
        result = CustomSet(self.elements)

        for element in other.elements:
            result.add(element)

        return result
