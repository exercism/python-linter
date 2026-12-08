
class MeteredSocket:
    def __init__(self, socket):
        self.socket = socket
        self._send_ops = 0
        self._send_bytes = 0
        self._recv_ops = 0
        self._recv_bytes = 0

    @property
    def send_ops(self):
        return self._send_ops

    @property
    def send_bytes(self):
        return self._send_bytes

    @property
    def recv_ops(self):
        return self._recv_ops

    @property
    def recv_bytes(self):
        return self._recv_bytes

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return self.socket.__exit__(exc_type, exc_value, traceback)

    def recv(self, bufsize, flags=0):
        data = self.socket.recv(bufsize, flags)
        self._recv_ops += 1
        self._recv_bytes += len(data)
        return data

    def send(self, data, flags=0):
        sent = self.socket.send(data, flags)
        self._send_ops += 1
        self._send_bytes += sent
        return sent


class MeteredFile:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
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

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return super().__exit__(exc_type, exc_value, traceback)

    def read(self, size=-1):
        data = super().read(size)
        self._read_ops += 1
        self._read_bytes += len(data)
        return data

    def write(self, data):
        written = super().write(data)
        self._write_ops += 1
        self._write_bytes += written
        return written

    def __iter__(self):
        return self

    def __next__(self):
        line = self.readline()
        if line == b"" or line == "":
            raise StopIteration
        return line

    def readline(self, *args, **kwargs):
        line = super().readline(*args, **kwargs)
        self._read_ops += 1
        self._read_bytes += len(line)
        return line
