def is_valid(isbn):
    # validity check
    isbn = isbn.replace("-","")
    digits = [i for i in isbn]
    print(digits)

    match digits:
        case _ if len(digits) != 10:
            print("case 1")
            return False
        case _ if (not digits[-1] == "X") and (not digits[-1].isdigit()):
            print("case 2")
            return False
        case _ if not all([i.isdigit() for i in digits[:-1]]):
            print("case 3")
            return False
    
    # sum check
    digit_sum = [10 if i == "X" else int(i) for i in digits]
    sum = 0
    for count, digit in enumerate(digit_sum):
        sum += digit*(10-count)
    return not sum % 11