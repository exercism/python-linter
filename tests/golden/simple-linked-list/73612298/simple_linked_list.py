"""Implement a singly linked list for a music playlist."""


class EmptyListException(Exception):
    """Raised when an operation requires a node from an empty list."""

    def __init__(self, message):
        super().__init__(message)
        self.message = message


class Node:
    """Store a value and a reference to the next node."""

    def __init__(self, value):
        self._value = value
        self._next = None

    def value(self):
        """Return the value stored in the node."""
        return self._value

    def next(self):
        """Return the next node, or None if there is no next node."""
        return self._next


class LinkedList:
    """A last-in, first-out collection built from linked nodes."""

    def __init__(self, values=None):
        self._head = None
        self._length = 0

        if values is not None:
            for value in values:
                self.push(value)

    def __iter__(self):
        """Iterate from the head node to the end of the list."""
        current_node = self._head
        while current_node is not None:
            yield current_node.value()
            current_node = current_node.next()

    def __len__(self):
        """Return the number of nodes in the list."""
        return self._length

    def head(self):
        """Return the head node or raise an exception if the list is empty."""
        if self._head is None:
            raise EmptyListException("The list is empty.")
        return self._head

    def push(self, value):
        """Add a value to the head of the list."""
        new_node = Node(value)
        new_node._next = self._head
        self._head = new_node
        self._length += 1

    def pop(self):
        """Remove and return the value at the head of the list."""
        head_node = self.head()
        self._head = head_node.next()
        self._length -= 1
        return head_node.value()

    def reversed(self):
        """Return a new linked list with the values in reverse order."""
        return LinkedList(list(self))