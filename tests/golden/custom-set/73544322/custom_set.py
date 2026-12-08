
class CustomSet:
    def __init__(self, elements=None):
        if elements is None:
            elements = []
class CustomSet:
    def __init__(self, elements=None):
        if elements is None:
            elements = []

        self.elements = []

        for item in elements:
            if item not in self.elements:
                self.elements.append(item)

    def isempty(self):
        return len(self.elements) == 0

    def __contains__(self, element):
        return element in self.elements

    def __eq__(self, other):
        if not isinstance(other, CustomSet):
            return False

        return (
            len(self.elements) == len(other.elements)
            and all(item in other.elements for item in self.elements)
        )

    def add(self, element):
        if element not in self.elements:
            self.elements.append(element)

    def intersection(self, other):
        return CustomSet(
            [item for item in self.elements if item in other.elements]
        )

    def isdisjoint(self, other):
        return all(item not in other.elements for item in self.elements)

    def issubset(self, other):
        return all(item in other.elements for item in self.elements)

    def is_superset(self, other):
        return other.issubset(self)

    def union(self, other):
        return CustomSet(self.elements + other.elements)

    def difference(self, other):
        return CustomSet(
            [item for item in self.elements if item not in other.elements]
        )

    # Support the - operator
    def __sub__(self, other):
        return self.difference(other)

    # Support the + operator
    def __add__(self, other):
        return self.union(other)


        self.elements = []

        for item in elements:
            if item not in self.elements:
                self.elements.append(item)

    def isempty(self):
        return len(self.elements) == 0

    def __contains__(self, element):
        return element in self.elements

    def __eq__(self, other):
        if not isinstance(other, CustomSet):
            return False

        return (
            len(self.elements) == len(other.elements)
            and all(item in other.elements for item in self.elements)
        )

    def add(self, element):
        if element not in self.elements:
            self.elements.append(element)

    def intersection(self, other):
        result = []

        for item in self.elements:
            if item in other.elements:
                result.append(item)

        return CustomSet(result)

    def isdisjoint(self, other):
        for item in self.elements:
            if item in other.elements:
                return False

        return True

    def issubset(self, other):
        for item in self.elements:
            if item not in other.elements:
                return False

        return True

    def is_superset(self, other):
        return other.issubset(self)

    def union(self, other):
        result = CustomSet(self.elements)

        for item in other.elements:
            result.add(item)

        return result

    def difference(self, other):
        result = []

        for item in self.elements:
            if item not in other.elements:
                result.append(item)

        return CustomSet(result)
