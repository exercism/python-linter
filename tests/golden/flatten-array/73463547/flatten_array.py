"""Module to flatten a given array containing Null and / or nested elements"""

def flatten(iterable):
    """Flatten a given array containing Null and / or nested elements"""
    if not iterable and  type(iterable)==list:
        return []

    res = []
    for i in iterable:
        if type(i) == list:
            nested = []
            for ele in i:
                nested = flatten(i)
            res += nested
        if i is not None and type(i) != list:
            res.append(i)
    return res