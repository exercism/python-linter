
class Node:
    def __init__(self, value, succeeding=None, previous=None):
        self.value = value
        self.next = succeeding
        self.previous = previous


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def push(self, value):
        new_node = Node(value, previous=self.tail)

        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next = new_node

        self.tail = new_node
        self.length += 1

    def pop(self):
        if self.length == 0:
            raise IndexError("List is empty")

        value = self.tail.value
        self.tail = self.tail.previous

        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None

        self.length -= 1
        return value

    def shift(self):
        if self.length == 0:
            raise IndexError("List is empty")

        value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None
        else:
            self.head.previous = None

        self.length -= 1
        return value

    def unshift(self, value):
        new_node = Node(value, succeeding=self.head)

        if self.head is None:
            self.tail = new_node
        else:
            self.head.previous = new_node

        self.head = new_node
        self.length += 1

    def delete(self, value):
        current = self.head

        while current is not None:
            if current.value == value:

                if current.previous is None:
                    self.head = current.next
                else:
                    current.previous.next = current.next

                if current.next is None:
                    self.tail = current.previous
                else:
                    current.next.previous = current.previous

                self.length -= 1
                return

            current = current.next

        raise ValueError("Value not found")

    def __len__(self):
        return self.length

    def __iter__(self):
        current = self.head

        while current is not None:
            yield current.value
            current = current.next
