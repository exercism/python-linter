def decode(string):
    if not string:
        return ""
    output = []
    mnożnik = []
    for n in string[0:len(string)+1]:
        if n.isdigit():
            mnożnik.append(n)
        else:
            if mnożnik == []:
                output.append(n)
            else:
                output.append(int("".join(mnożnik)) * n)
                mnożnik = []
    return "".join(output)
    
def encode(string):
    if not string:
        return ""
    actual_letter = string[0]
    count = 0
    output = []
    for n in string:
        if actual_letter == n: 
            count += 1
        if actual_letter != n:
            if count > 1:
                output.append(str(count) + actual_letter)
            else:
                output.append(actual_letter)
            count = 1
            actual_letter = n
    if count > 1:
        output.append(str(count) + actual_letter)
    else:
        output.append(actual_letter)
    return "".join(output)
