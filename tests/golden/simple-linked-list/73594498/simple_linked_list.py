class EmptyListException(Exception):
    """
    Exception raised when the linked list is empty
    
    message: explanation of the error.
    """
    def __init__(self, message):
        self.message = message

class Node:
    def __init__(self, value):
        self.data = value
        self.nextNode = None

    def value(self):
        return self.data

    def next(self):
        return self.nextNode


class LinkedList:
    def __init__(self, values=None):
        if not values or values == []:
            self.tail = None
            self.root = None
            self.length = 0
            return

        self.tail = Node(values[0])
        self.length = len(values)
        if self.length == 1:
            self.root = self.tail
            return
        appendedNode = self.tail
        for value in values[1:]:
            currentNode = Node(value)
            currentNode.nextNode = appendedNode
            appendedNode = currentNode
        self.root = currentNode

    def __iter__(self):
        currentNode = self.root
        if not currentNode:
            return
        while currentNode:
            yield currentNode.value()
            currentNode = currentNode.nextNode
    
    def __len__(self):
        return self.length

    def head(self):
        if not self.root:
            raise EmptyListException("The list is empty.")
        return self.root

    def push(self, value):
        appendedNode = self.root
        self.root = Node(value)
        self.root.nextNode = appendedNode
        if self.tail == None:
            self.tail = self.root
        self.length += 1

    def pop(self):
        if not self.root:
            raise EmptyListException("The list is empty.")
        returnHead = self.root
        self.root = self.root.nextNode
        self.length -= 1
        return returnHead.value()

    def reversed(self):
        if self.length == 0:
            return []
        selectNode = iter(self)
        currentNode = next(selectNode)
        reversal = [currentNode]
        while True:
            try:
                currentNode = next(selectNode)
                reversal.insert(0, currentNode)
            except:
                return reversal