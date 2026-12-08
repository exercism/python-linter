"""
Reads and writes a circular buffer.
"""

class BufferFullException(BufferError):
    """Exception raised when CircularBuffer is full.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


class BufferEmptyException(BufferError):
    """Exception raised when CircularBuffer is empty.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


class CircularBuffer:
    """
    Reads and writes a circular buffer.
    """
    def __init__(self, capacity):
        """
        Creates an empty buffer with the specified capacity.
        """
        self.capacity = capacity
        self.buffer = []

    def read(self):
        """
        Reads (removes and returns) the oldest item in the data, throwing an exception if it is empty.
        """
        if self.buffer == []:
            raise BufferEmptyException("Circular buffer is empty")
        return self.buffer.pop(0)

    def write(self, data):
        """
        Adds an item to the buffer, throwing an exception if it is already full.
        """
        if len(self.buffer) == self.capacity:
            raise BufferFullException("Circular buffer is full")
        self.buffer.append(data)

    def overwrite(self, data):
        """
        Adds an item to the buffer, replacing (removing) the oldest item if it is already full.
        """
        if len(self.buffer) == self.capacity:
            self.buffer.pop(0)
        self.buffer.append(data)

    def clear(self):
        """
        Clears every item in the buffer.
        """
        self.buffer = []
