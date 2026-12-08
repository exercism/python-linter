"""Implement basic list operations without built-in equivalents."""


def append(list1, list2):
    """Return a new list with list2 added after list1."""
    result = []
    for item in list1:
        result.append(item)
    for item in list2:
        result.append(item)
    return result


def concat(lists):
    """Return a flattened list containing all items from the input lists."""
    result = []
    for current_list in lists:
        for item in current_list:
            result.append(item)
    return result


def filter(function, items):
    """Return items for which function(item) is true."""
    result = []
    for item in items:
        if function(item):
            result.append(item)
    return result


def length(items):
    """Return the number of items."""
    count = 0
    for item in items:
        count += 1
    return count


def map(function, items):
    """Return the results of applying function to each item."""
    result = []
    for item in items:
        result.append(function(item))
    return result


def foldl(function, items, initial):
    """Fold items into the accumulator from left to right."""
    accumulator = initial
    for item in items:
        accumulator = function(accumulator, item)
    return accumulator


def foldr(function, items, initial):
    """Fold items into the accumulator from right to left."""
    accumulator = initial
    for index in range(length(items) - 1, -1, -1):
        accumulator = function(accumulator, items[index])
    return accumulator


def reverse(items):
    """Return a new list with the items in reverse order."""
    result = []
    for item in items:
        result = [item] + result
    return result