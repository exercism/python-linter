# checks: unnecessary-comprehension, consider-using-set-comprehension
"""Comprehensions that only copy what they loop over."""


def copies(numbers, pairs, scores):
    """Copy collections in several ways."""
    listed = [number for number in numbers]  # [unnecessary-comprehension]
    unique = {number for number in numbers}  # [unnecessary-comprehension]
    mapping = {key: value for key, value in pairs}  # [unnecessary-comprehension]
    rebuilt = {key: value for key, value in scores.items()}  # [unnecessary-comprehension]
    tuples = [(left, right) for left, right in pairs]  # [unnecessary-comprehension]
    return listed, unique, mapping, rebuilt, tuples


def real_work(numbers, pairs):
    """Comprehensions that change, filter or reorder what they loop over."""
    doubled = [number * 2 for number in numbers]
    evens = [number for number in numbers if number % 2 == 0]
    swapped = {value: key for key, value in pairs}
    flipped = [(right, left) for left, right in pairs]
    nested = [cell for row in numbers for cell in row]
    lazy = (number for number in numbers)
    firsts = [left for left, _ in pairs]
    return doubled, evens, swapped, flipped, nested, lazy, firsts


def sets(words):
    """Build sets of lengths."""
    lengths = set([len(word) for word in words])  # [consider-using-set-comprehension]
    better = {len(word) for word in words}
    plain = set(words)
    return lengths, better, plain


async def fetch(source):
    """Async comprehensions are left alone."""
    return [item async for item in source]
