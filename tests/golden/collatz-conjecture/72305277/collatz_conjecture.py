def steps(number):
    list_number = []
    list_number.append(number)
    for x in list_number:
        if x <= 0:
            raise ValueError("Only positive integers are allowed")
        elif x == 1:
            return len(list_number)-1
        elif x % 2 == 0 and x != 1:
            list_number.append(x//2)
        elif x % 2 != 0 and x != 1:
            list_number.append(x*3+1)
        
