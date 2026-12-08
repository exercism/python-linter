"""Module for basic list operations"""

def append(list1, list2):
    """given two lists, add all items in the second list to the end of the first list"""
    list1 += list2

    return list1


def concat(lists):
    """given a series of lists, combine all items in all lists into one flattened list"""
    new_list = []
    for a_list in lists:
        new_list = append(new_list, a_list)

    return new_list

def filter(function, a_list):
    """given a predicate and a list, return the list of all items for which predicate(item) is True"""
    return [elm for elm in a_list if function(elm)]


def length(list):
    """given a list, return the total number of items within it"""
    compter = 0
    for _ in list:
        compter += 1
    return compter

def map(function, a_list):
    """given a function and a list, return the list of the results of applying function(item) on all items"""
    if list:
        return [function(elm) for elm in a_list]

    return []


def foldl(function, list, initial):
    """given a function, a list, and initial accumulator, fold (reduce) each item into the accumulator from the left"""
    total = initial
    result = []
    for elm in list:
        total = function(total, elm)

    return total


def foldr(function, list, initial):
    """given a function, a list, and an initial accumulator, fold (reduce) each item into the accumulator from the right"""
    total = initial
    result = []
    for elm in list[::-1]:
        total = function(total, elm)

    return total


def reverse(list):
    """given a list, return a list with all the original items, but in reversed order"""
    return list[::-1]
