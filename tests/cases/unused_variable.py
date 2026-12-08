# checks: unused-variable, unused-argument
"""Variables and arguments that a function never uses."""


def two_fer(name="you", greeting="Hello"):  # [unused-argument]
    message = f"One for {name}, one for me."
    unused = 0  # [unused-variable]
    _ = 1
    _ignored = 1  # [unused-variable]
    return message


def score(word):
    total = 0
    for index, letter in enumerate(word):  # [unused-variable]
        total += ord(letter)
    for _, letter in enumerate(word):
        total += 1
    return total


def callback_cb(event):
    return 1


def parse(text):
    try:
        return int(text)
    except ValueError as error:  # [unused-variable]
        return None


def outer():
    def helper():  # [unused-variable]
        return 1
    first, second = 1, 2  # [unused-variable]
    return first


class Shape:
    def area(self):
        raise NotImplementedError

    def perimeter(self, scale):
        pass

    def resize(self, factor, *args, **kwargs):  # [unused-argument, unused-argument, unused-argument]
        return self


def uses_locals(value):
    copy = value
    return locals()
