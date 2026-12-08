"""module to implement single linked list & list nodes"""

class EmptyListException(Exception):
    """class module for class exception """
    def __init__(self, message):
        self.message = message

class Node:
    """class module for linked list nodes """
    def __init__(self, value, next_node):
        """initiator of value & single link """
        self._value = value
        self._next = next_node

    def value(self):
        """fn to return node's value """
        return self._value

    def next(self):
        """fn to return node's pointer to next node """
        return self._next


class LinkedList:
    """class module for single linked list """
    def __init__(self, values=None):
        """initiator of linked list with attribute: top """
        self._top = None
        if values:
            for item in values:
                if self._top:
                    new_node = Node(item, self._top)
                else:
                    new_node = Node(item, None)
                   
                self._top = new_node

    def __iter__(self):
        """ fn to support iteration of class """
        current = self._top
        while current is not None:
            yield current.value()
            current = current._next     
        
    def __len__(self):
        """fn to support getting length of class iterator """
        node_count = 0
        if not self._top:
            return node_count

        first_node = self._top
        node_count += 1

        next_node = first_node._next
        while next_node:
            node_count += 1
            next_node = next_node._next

        return node_count

    def head(self):
        """fn to return item on top of stack """
        if not self._top:
            raise EmptyListException('The list is empty.')
        return self._top

    def push(self, value):
        """fn to add to top of stack & reset stack top """
        new_node = Node(value, self._top)
        self._top = new_node
        return


    def pop(self):
        """fn to return the top stack item & reset stack top """
        if not self._top:
            raise EmptyListException('The list is empty.')
        next_out = self._top
        self._top = next_out._next
        return next_out.value()

    def reversed(self):
        """ fn to reverse the stack  (FIFO) """
        if not self._top:
            return LinkedList()

        new_sut = LinkedList([self.pop()])
        for node in self:
            new_sut.push(self.pop())

        return new_sut