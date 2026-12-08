
class Node:
    def __init__(self, value):
        self.data = value
        self.next_node = None

    def value(self):
        return self.data

    def next(self):
        return self.next_node

    def set_next(self, node):
        self.next_node = node


class EmptyListException(Exception):
    pass


class LinkedList:
    def __init__(self, values=[]):
        self.first = None

        for value in values:
            self.push(value)

    def __len__(self):
        count = 0
        current = self.first

        while current is not None:
            count += 1
            current = current.next()

        return count

    def __iter__(self):
        current = self.first

        while current is not None:
            yield current.value()
            current = current.next()

    def head(self):
        if self.first is None:
            raise EmptyListException("The list is empty.")
        return self.first

    def push(self, value):
        new_node = Node(value)
        new_node.set_next(self.first)
        self.first = new_node

    def pop(self):
        if self.first is None:
            raise EmptyListException("The list is empty.")

        node = self.first
        self.first = self.first.next()
        return node.value()

    def reverse(self):
        previous = None
        current = self.first

        while current is not None:
            next_node = current.next()
            current.set_next(previous)
            previous = current
            current = next_node

        self.first = previous

    def reversed(self):
        result = LinkedList()

        for value in self:
            result.push(value)

        return result
