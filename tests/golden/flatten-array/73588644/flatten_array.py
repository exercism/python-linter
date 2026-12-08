def flatten(iterable):
    flat = []
    for item in iterable:
        if item == 'null':
            continue
        elif type(item) == list:
            item = flatten(item)
            flat.extend(item)
        elif type(item) == int:
            flat.append(item)
    if len(flat) == 0:
        return []
    return flat