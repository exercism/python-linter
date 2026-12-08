def is_armstrong_number(number):
    res = list(map(int, str(number)))
    power = (len(res))
    #print(res)
    all = 0
    for i in res:
        all = pow(i,power) + all 
        #print(all)
        if number == all:
            print("this is an armstrong number")
        else:
            print("this is not an armstrong number")
    return all
print(is_armstrong_number(9))