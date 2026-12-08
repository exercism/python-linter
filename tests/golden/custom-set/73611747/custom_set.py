class CustomSet:
    def __init__(self, elements=None):
        self.elements = []
        if elements is not None:
            for element in elements:
                if element not in self.elements:
                    self.elements.append(element)

    def isempty(self):
        return len(self.elements) == 0

    def __contains__(self, element):
        return element in self.elements

    def issubset(self, other):
        if isinstance(other, CustomSet):
            return all(other.__contains__(element) for element in self.elements) or self.isempty()
        return self.__contains__(other)

    def isdisjoint(self, other):
        if isinstance(other, CustomSet):
            return all(not self.__contains__(element) for element in other.elements)
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, CustomSet):
            return self.issubset(other) and other.issubset(self)
        return NotImplemented

    def add(self, element):
        if ~self.__contains__(element):
            self.elements.append(element)

    def intersection(self, other):
        if isinstance(other, CustomSet):
            return CustomSet([element for element in other.elements if self.__contains__(element)])
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, CustomSet):
            return CustomSet([element for element in self.elements if not other.__contains__(element)])
        return CustomSet([element for element in self.elements if other != element])

    def __add__(self, other):
        if isinstance(other, CustomSet):
            return CustomSet(self.elements + other.elements)
        return self.add(element)
