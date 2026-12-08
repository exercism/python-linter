"""Roman numeral generator.
   M	D	C	L	X	V	I
1000	500	100	50	10	5	1
"""

def calc(str_num, low, med, high):
    """Returns the roman numeral for the single-digit value.
    Parameters:
        str_number (str): the number to convert
        low (str): the low roman numeral to use
        med (str): the medium roman numeral to use
        high (str): the high roman numeral to use
    Returns:
        str: A roman numeral
    """
    num = int(str_num)
    if 1 <= num <= 3: return low * num
    if num == 4: return f"{low}{med}" 
    if 5 <= num <= 8: return f"{med}{low * (num - 5)}"
    if num == 9: return f"{low}{high}"
    return ""

def roman(number):
    """Converts a number between 1 and 3,999 to a roman numeral.
    Parameters:
        number (int): the number to convert
    Returns:
        str: A roman numeral    
    """
    if not 0 < number < 4000:
        raise ValueError("out of range")

    str_num = f"{number}"

    numerals = []

    while str_num:
        str_len = len(str_num)
        digit = str_num[0]
        result = ""
        if 1 == str_len: result = calc(digit, "I", "V", "X")
        if 2 == str_len: result = calc(digit, "X", "L", "C")
        if 3 == str_len: result = calc(digit, "C", "D", "M")
        if 4 == str_len: result = calc(digit, "M", "V̅", "X̅")

        if result: numerals.append(result)
        str_num = str_num[1:]

    return "".join(numerals)
