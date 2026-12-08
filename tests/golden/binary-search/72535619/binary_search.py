"""Finding a value in a list using binary search"""

def find(search_list, value):
    """Using if, elif and else statements with a while loop I can constantly cut the listi n half until said value is found."""

    og_list = search_list.copy()
    
    while search_list:

        mid_index = len(search_list) // 2
        mid_value = search_list[mid_index]

        if value == mid_value:
            return og_list.index(value)

        elif value > mid_value:
            del search_list[:mid_index + 1]

        elif value < mid_value:
            del search_list[mid_index:]

    else:
        raise ValueError("value not in array")
