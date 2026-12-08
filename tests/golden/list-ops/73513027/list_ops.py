def append(list1, list2):
    result = []

    for item in list1:
        result.append(item)

    for item in list2:
        result.append(item)

    return result


def concat(lists):
    result = []

    for items in lists:
        for item in items:
            result.append(item)

    return result


def filter(function, items):
    result = []

    for item in items:
        if function(item):
            result.append(item)

    return result


def append(list1, list2):
    result = []

    for item in list1:
        result.append(item)

    for item in list2:
        result.append(item)

    return result


def concat(lists):
    result = []

    for items in lists:
        for item in items:
            result.append(item)

    return result


def filter(function, items):
    result = []

    for item in items:
        if function(item):
            result.append(item)

    return result


def length(items):
    count = 0

    for item in items:
        count += 1

    return count


def map(function, items):
    result = []

    for item in items:
        result.append(function(item))

    return result


def foldl(function, items, initial):
    accumulator = initial

    for item in items:
        accumulator = function(accumulator, item)

    return accumulator


def foldr(function, items, initial):
    accumulator = initial
    index = length(items) - 1

    while index >= 0:
        accumulator = function(accumulator, items[index])
        index -= 1

    return accumulator


def reverse(items):
    result = []
    index = length(items) - 1

    while index >= 0:
        result.append(items[index])
        index -= 1

    return result