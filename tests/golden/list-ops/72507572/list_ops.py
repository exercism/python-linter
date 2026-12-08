def append(list1, list2):
    list1 += list2
    return list1


def concat(lists):
    flat = [item for sublist in lists for item in sublist]
    return flat


def filter(function, list):
    res = filter(function, list)
    return list(res) 


def length(list):
    return len(list)


def map(function, list):
    
    return list(map(function, list))


def foldl(function, list, initial):
    from functools import reduce

    reduce(function, list, initial)
    return 


def foldr(function, list, initial):
    from functools import reduce

    list.reverse()
    res = reduce(function, list, initial)
    return res


def reverse(list):
    list.reverse()
    return list
