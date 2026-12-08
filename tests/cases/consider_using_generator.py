# checks: consider-using-generator, use-a-generator
"""List comprehensions passed to functions that take any iterable."""


def summary(numbers, words):
    """Summarise some numbers."""
    total = sum([number * 2 for number in numbers])  # [consider-using-generator]
    largest = max([len(word) for word in words])  # [consider-using-generator]
    smallest = min([len(word) for word in words], default=0)  # [consider-using-generator]
    frozen = tuple([word.upper() for word in words])  # [consider-using-generator]
    copied = list([word for word in words if word])  # [consider-using-generator]
    return total, largest, smallest, frozen, copied


def checks(numbers):
    """Check some numbers."""
    if any([number < 0 for number in numbers]):  # [use-a-generator]
        return "negative"
    if all([number % 2 == 0 for number in numbers]):  # [use-a-generator]
        return "even"
    return "mixed"


def fine(numbers):
    """Generators, several arguments and other functions."""
    total = sum(number for number in numbers)
    both = max([1, 2], [number for number in numbers])
    ordered = sorted([number for number in numbers])
    return total, both, ordered, sum([1, 2, 3])


async def waiting(numbers):
    """An await inside the comprehension would need an async generator."""
    return sum([await number for number in numbers])
