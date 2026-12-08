"""Implement a custom set data structure."""
class CustomSet:
    """Represent an ordered set without duplicate elements with a list."""
    def __init__(self, elements: list | None = None) -> None:
        """Create a set from an iterable of elements."""
        self.custom_set = []
        if elements:
            elements = sorted(elements)
            self.custom_set.append(elements[0])
            for index, item in enumerate(elements[1:]):
                if item != elements[index]:
                    self.custom_set.append(item)

    def isempty(self) -> bool:
        """Return whether the set contains no elements."""
        return not self.custom_set

    def __len__(self) -> int:
        """Return the number of elements in the set."""
        return len(self.custom_set)

    def __contains__(self, element: int) -> bool:
        """Return whether an element belongs to the set."""
        return element in self.custom_set

    def issubset(self, other: CustomSet) -> bool:
        """Return whether this set is a subset of another set."""
        for element in self.custom_set:
            if element not in other:
                return False
        return True

    def isdisjoint(self, other: CustomSet) -> bool:
        """Return whether two sets share no common elements."""
        if self.custom_set and not other.isempty():
            for element in other:
                if element in self.custom_set:
                    return False
        return True

    def __eq__(self, other: CustomSet) -> bool:
        """Return whether this set is equal to another set."""
        if not isinstance(other, CustomSet):
            return False
        if len(self.custom_set) == len(other):
            if len(self.custom_set) == 0:
                return True
            return all(
                item_1 == item_2 for item_1, item_2 in zip(self.custom_set, other)
            )
        return False

    def __hash__(self) -> int:
        """Return a hash value based on the set contents."""
        return hash(tuple(self.custom_set))

    def add(self, element: int) -> None:
        """Add an element while preserving uniqueness and order."""
        for index, item in enumerate(self.custom_set):
            if element == item:
                return
            if element < item:
                self.custom_set.insert(index, element)
                return
        self.custom_set.append(element)

    def intersection(self, other: CustomSet) -> CustomSet:
        """Return the intersection of two sets."""
        new_custom_set = []
        for element in other:
            if element in self.custom_set:
                new_custom_set.append(element)
        return CustomSet(new_custom_set)

    def __sub__(self, other: CustomSet) -> CustomSet:
        """Return the set difference."""
        new_custom_set = []
        for element in self.custom_set:
            if element not in other:
                new_custom_set.append(element)
        return CustomSet(new_custom_set)

    def __add__(self, other: CustomSet) -> CustomSet:
        """Return the union of two sets."""
        new_custom_set = self.custom_set.copy()
        new_custom_set.extend(other)
        return CustomSet(new_custom_set)

    def __iter__(self):
        """Iterate over the set elements."""
        yield from self.custom_set

    def __str__(self) -> str:
        """Return a string representation of the set."""
        return f"\{{", ".join(self.custom_set)}\}"
    