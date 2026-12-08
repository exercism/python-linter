def is_valid(isbn):
    new_str = str(isbn)
    new_code = new_str.replace("-", "")
    if len(new_code) != 10:
        return False
    new_list = []
    for idx, char in enumerate(new_code):
        if char in ("x", "X"):
            if idx != 9:
                return False
            val = 10
        elif char.isdigit():
            val = int(char)
        else:
            return False
        new_list.append(val)
    a,b,c,d,e,f,g,h,i,j = new_list
    result = (a * 10 + b * 9 + c * 8 + d * 7 + e * 6 + f * 5 + g * 4 + h * 3 + i * 2 + j * 1) % 11
    return result == 0
