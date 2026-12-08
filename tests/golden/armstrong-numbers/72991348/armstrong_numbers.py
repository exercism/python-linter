def is_armstrong_number(number):
    numdigits = len(str(number))
    x = numdigits
    numtest = 0
    while x > 0:
        numtest = numtest + (int(str(number)[-x]) ** numdigits)
        x = x - 1
    else:
        if numtest == number:
            return True
        else:
            return False