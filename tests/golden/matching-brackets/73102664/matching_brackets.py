"""
Given a string containing brackets [], braces {}, parentheses (), or any combination thereof, verifies that any and all pairs are matched and nested correctly.
"""

opening = ["(", "{", "["]
closing = [")", "}", "]"]

def is_paired(input_string):
    """
    Given a string containing brackets [], braces {}, parentheses (), or any combination thereof, verifies that any and all pairs are matched and nested correctly.
    """
    opens = []
    for index, character in enumerate(input_string):
        if character in opening:
            opens.append(character)
        if character in closing:
            if opens == []:
                return False
            if opening.index(opens[-1]) == closing.index(character):
                opens.pop()
            else:
                return False
    if opens != []:
        return False
    return True
            
            