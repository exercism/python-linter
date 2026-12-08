"""Module providing function to take a nested array of any depth and return a fully flattened array."""
def flatten(iterable: list):
    """Module providing function to take a nested array of any depth and return a fully flattened array.
    Parameters:
    iterable (list): a nested list of any depth inside

    Returns:
    a flattened list with no sub-list    
    """
    position = 0
    if len(iterable) != 0:
        while position != len(iterable) - 1 or type(iterable[position]) == list:
            if type(iterable[position]) == list:
                new_iterable = iterable[:position]
                for item in iterable[position]:
                    new_iterable.append(item)
                if position < len(iterable) - 1:
                    new_iterable += iterable[position+1:]
                iterable = new_iterable
            else:
                position += 1
            if len(iterable) == 0:
                break
    clean_iterable = []
    for item in iterable:
        if item != None:
            clean_iterable.append(item)
    return clean_iterable  