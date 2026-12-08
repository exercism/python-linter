# checks: consider-using-with
"""Resources opened outside a with statement."""
import subprocess
import threading


def read(path):
    handle = open(path, encoding="utf-8")  # [consider-using-with]
    text = handle.read()
    handle.close()
    return text


def read_inline(path):
    return open(path, encoding="utf-8").read()


def read_with(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def first_line(path):
    lines = open(path, encoding="utf-8").readlines()  # [consider-using-with]
    return lines[0]


def run(command):
    process = subprocess.Popen(command)
    with process:
        return process.wait()


class Counter:
    """A counter shared between threads."""

    def __init__(self):
        self.lock = threading.Lock()
        self.count = 0

    def increment(self):
        """Add one."""
        self.lock.acquire()  # [consider-using-with]
        self.count += 1
        self.lock.release()
