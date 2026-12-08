def flatten(iterable):
    result = []
    return get_integer_value(iterable, result)
    

def get_integer_value(value_list, result_list):
    for value in value_list:
        if type(value) == list:
            get_integer_value(value, result_list)

        if type(value) == int:
            result_list.append(value)

    return result_list