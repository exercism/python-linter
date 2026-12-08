"""flatten lists"""
def flatten(iterable):
    """recursively flatten a list"""
    flat_list = []
    for entry in iterable:
        if type(entry) is list:
            flat_list.extend(flatten(entry))
        elif entry is not None:
            flat_list.append(entry)
    return flat_list
