def flatten(iterable):
    flat_array = []

    for x in iterable:
        if x is None:
            continue

        if type(x) is not list:
            flat_array.append(x)
            continue
        flat_array += flatten(x)

    return flat_array