# checks: redefined-argument-from-local, consider-swap-variables, consider-using-get, super-with-arguments
"""Small refactorings."""
SCORES = {"a": 1, "b": 2}


def total(numbers, number):
    for number in numbers:  # [redefined-argument-from-local]
        print(number)
    for _ in numbers:
        print(numbers)
    try:
        return sum(numbers)
    except TypeError as numbers:  # [redefined-argument-from-local]
        return numbers


def swap(first, second):
    temp = first  # [consider-swap-variables]
    first = second
    second = temp
    return first, second


def score(letter):
    if letter in SCORES:  # [consider-using-get]
        value = SCORES[letter]
    else:
        value = 0
    return value


def lookup(table, letter):
    if letter in table:
        value = table[letter]
    else:
        value = 0
    return value


class Animal:
    """An animal."""

    def __init__(self, name):
        self.name = name


class Dog(Animal):
    """A dog."""

    def __init__(self, name):
        super(Dog, self).__init__(name)  # [super-with-arguments]

    def speak(self):
        """Bark."""
        return super(Animal, self).__str__()
