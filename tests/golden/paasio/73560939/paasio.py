
class MeteredFile:
    def __init__(self):
        super().__init__()
        self._read_ops = 0
        self._read_bytes = 0
        self._write_ops = 0
        self._write_bytes = 0

    @property
    def read_ops(self):
        return self._read_ops

    @property
    def read_bytes(self):
        return self._read_bytes

    @property
    def write_ops(self):
        return self._write_ops

    @property
    def write_bytes(self):
        return self._write_bytes

    def read(self, size=-1):
        data = super().read(size)
        self._read_ops += 1
        self._read_bytes += len(data)
        return data

    def readline(self, size=-1):
        data = super().readline(size)
        self._read_ops += 1
        self._read_bytes += len(data)
        return data

    def write(self, data):
        result = super().write(data)
        self._write_ops += 1
        self._write_bytes += result
        return result

    def __iter__(self):
        while True:
            line = self.readline()
            if not line:
                break
            yield line

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return super().__exit__(
            exc_type, exc_value, traceback
        )


class MeteredSocket:
    def __init__(self, socket):
        self.socket = socket
        self._recv_ops = 0
        self._recv_bytes = 0
        self._send_ops = 0
        self._send_bytes = 0

    @property
    def recv_ops(self):
        return self._recv_ops

    @property
    def recv_bytes(self):
        return self._recv_bytes

    @property
    def send_ops(self):
        return self._send_ops

    @property
    def send_bytes(self):
        return self._send_bytes

    def recv(self, size, *args):
        data = self.socket.recv(size, *args)
        self._recv_ops += 1
        self._recv_bytes += len(data)
        return data

    def send(self, data, *args):
        result = self.socket.send(data, *args)
        self._send_ops += 1
        self._send_bytes += result
        return result

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return self.socket.__exit__(
            exc_type, exc_value, traceback
        )

    def __getattr__(self, name):
        return getattr(self.socket, name)
