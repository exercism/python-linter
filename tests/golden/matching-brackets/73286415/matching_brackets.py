"""这个文件用于判断所有括号对是否都匹配且嵌套正确"""

def is_paired(input_string):
    """传入一个字符串：input_string，判断字符串中所有括号对是否都匹配且嵌套正确"""
    bracket_left = ["[","{","("]
    bracket_right = ["]","}",")"]
    partner = []
    for char in input_string:
        if char in bracket_left:
            partner.append(char)
        elif char in bracket_right:
            if partner == []:
                return False
            if partner[-1] == bracket_left[bracket_right.index(char)]:
                partner.pop(-1)
            else:
                return False
    return partner == []