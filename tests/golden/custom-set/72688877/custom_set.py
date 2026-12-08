class CustomSet:
    """
    A class to store values without duplicates
    """
    def __init__(self, elements=[]):
        self._elements = {}

        for element in elements:
            self._elements.setdefault(element, 1)

    @property
    def elements(self):
        return self._elements

    def isempty(self):
        return len(self._elements) == 0

    def __contains__(self, element):
        return element in self._elements

    def issubset(self, other):
        for element in self._elements:
            if element not in other.elements:
                return False
        return True

    def isdisjoint(self, other):
        return not any(element in other.elements for element in self.elements)

    def __eq__(self, other):
        # Once we've established they're the same length
        if len(self._elements) != len(other.elements):
            return False

        # We can just use issubset because it'll check every element 
        return self.issubset(other)

    def add(self, element):
        if not self.__contains__(element):
            self._elements.setdefault(element, 1)

    def intersection(self, other):
        return CustomSet([e for e in self._elements if e in other.elements])

    def __sub__(self, other):
        return CustomSet(e for e in self._elements if e not in other.elements)

    def __add__(self, other):
        return CustomSet([*self._elements, *other.elements])
