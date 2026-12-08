class BufferFullException(BufferError):
    """Exception raised when CircularBuffer is full."""

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class BufferEmptyException(BufferError):
    """Exception raised when CircularBuffer is empty."""

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class CircularBuffer:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.clear()

    def read(self):
        if self._count == 0:
            raise BufferEmptyException("Circular buffer is empty")

        value = self._buffer[self._read_idx]
        self._buffer[self._read_idx] = None
        self._read_idx = (self._read_idx + 1) % self.capacity
        self._count -= 1
        return value

    def write(self, data) -> None:
        if self._count == self.capacity:
            raise BufferFullException("Circular buffer is full")

        self._buffer[self._write_idx] = data
        self._write_idx = (self._write_idx + 1) % self.capacity
        self._count += 1

    def overwrite(self, data) -> None:
        if self._count < self.capacity:
            self.write(data)
        else:
            self._buffer[self._write_idx] = data
            self._write_idx = (self._write_idx + 1) % self.capacity
            self._read_idx = (self._read_idx + 1) % self.capacity

    def clear(self) -> None:
        self._buffer = [None] * self.capacity
        self._read_idx = 0
        self._write_idx = 0
        self._count = 0
