def append(list1, list2):
    list1.extend(list2)
    return list1


def concat(lists):
    concat_list =[]
    [concat_list.extend(list) for list in lists]
    return concat_list


def filter(function, list):
    return [item for item in list if function(item) is True ]


def length(list):
    return len(list)


def map(function, list):
    return [function(item) for item in list]


def foldl(function, list, initial):
    acc = initial
    for item in list:
        acc = function(acc,item)

    return acc

        


def foldr(function, list, initial):
    acc = initial
    for item in reversed(list):
        acc = function(acc,item)

    return acc


def reverse(list):
    list.reverse()
    return list
