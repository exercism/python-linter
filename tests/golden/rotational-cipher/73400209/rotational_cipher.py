"""
Rotating provided text based upon key provided.
"""

def rotate(text, key):
    # create abc str based upon rotation key provided
    abc = 'abcdefghijklmnopqrstuvwxyz'
    print(abc)
    # find current value and add number of keys 
    text_list = [letter for letter in text]
    print(text_list)
    result = []
    if key == 0:
        return text
    else:
        for value in text_list:
            print(f'VALUE IN FOR: {value}')
            if value != ' ' and value.isalpha():
                index_val = abc.index(value.lower())
                print(f'index_val = {index_val}')
                if index_val + key >= 26:
                    print('route1')
                    new_val = index_val + key - 26
                    new_list_value = abc[new_val]
                    new_list_value = new_list_value.upper() if value.isupper() else new_list_value
                    if len(text_list) == 1:
                        return new_list_value
                    else:
                        result += new_list_value
                else:
                    print('route2')
                    new_list_value = abc[index_val + key]
                    new_list_value = new_list_value.upper() if value.isupper() else new_list_value
                    print(f'NEW VALUE = {new_list_value}')
                    if len(text_list) == 1:
                        return new_list_value
                    else:
                        result += new_list_value
            else:
                result += value
        final_result = ''
        for value in result:
            final_result += value
        print(final_result)
        return final_result
        