import re

def is_valid(isbn) -> bool:
    if re.search("^(?:\d-?){9}[\dX]$", isbn):
        multiplier = 10
        sum = 0
        for char in isbn:
            if char == "-":
                continue
            if char == "X":
                char = "10"
            sum += int(char) * multiplier
            multiplier -= 1
            print(sum)
        return sum % 11 == 0
    else:
        return False
