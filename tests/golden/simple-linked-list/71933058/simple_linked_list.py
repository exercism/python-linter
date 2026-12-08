class EmptyListException(Exception):
    '''
    Generates an empty list exception with message
    '''
    def __init__(self, message):
        self.message = message
    


class Node:
    '''
    Creates and stores an element to be used in a singly linked list
    '''
    def __init__(self, value):
        self._value = value
        self._next = None

    def value(self):
        return self._value

    def next(self):
        return self._next


class LinkedList:
    '''
    Creates and manipulates a singly linked list with Node elements
    '''
    def __init__(self, values=None):
        '''
        Initialises a linked list with initial values if passed in
        '''
        self._head = None
        self._size = 0  # to efficiently track linked list size
        if values is not None:
            for value in values:
                self.push(value)

    def __iter__(self):
        '''
        Allows the linked list to be iterated through
        '''
        current = self._head
        while current is not None:
            yield current.value()
            current = current.next()

    def __len__(self):
        '''
        Returns the current size of the linked list
        '''
        return self._size

    def head(self):
        '''
        Raises an error if the linked list is empty, otherwise
        returns the head node
        '''
        if self._size == 0:
            raise EmptyListException('The list is empty.')
        return self._head

    def push(self, value):
        '''
        Adds value to the start of the linked list
        '''
        new_node = Node(value)
        if self._size == 0:
            self._head = new_node
        else:
            new_node._next = self._head
            self._head = new_node
        self._size += 1
        

    def pop(self):
        '''
        Removes the element at the top of the list and returns its value
        Raises an error if the list is empty
        '''
        if self._size == 0:
            raise EmptyListException('The list is empty.')
        value = self._head.value()
        self._head = self._head.next()
        self._size -= 1
        return value
        

    def reversed(self):
        '''
        Reverses the order of the elements in the linked list
        '''
        items = list(self)
        self = LinkedList(items)
        return self

