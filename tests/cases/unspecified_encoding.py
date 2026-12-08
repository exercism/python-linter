# checks: unspecified-encoding
"""Opening files."""
import io
from pathlib import Path

FILENAME = "words.txt"


def read_words(path):
    """Read words from files."""
    with open(path) as handle:  # [unspecified-encoding]
        words = handle.read().split()
    with open(path, "rb") as handle:
        data = handle.read()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("ok")
    with open(path, mode="a", encoding=None) as handle:  # [unspecified-encoding]
        handle.write("more")
    text = Path(FILENAME).read_text()  # [unspecified-encoding]
    Path(FILENAME).write_text(text, "utf-8")
    stream = io.open(FILENAME, "r")  # [unspecified-encoding]
    return words, data, stream


def write_lines(lines, mode="w"):
    """Write lines in a mode that defaults to text."""
    with open(FILENAME, mode) as handle:  # [unspecified-encoding]
        handle.writelines(lines)


def copy(source, mode):
    """The mode is unknown, so the call might be binary."""
    with open(source, mode) as handle:
        return handle.read()
