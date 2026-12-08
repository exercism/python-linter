


def prime_numbers_list(number):
    """" determine the nth prime number in a fster way"""
    if number < 1:
        raise ValueError('there is no zeroth prime')
    prime_list=[2] #include the first prime number
    count=3 #start count at next prime number
    while len(prime_list)< number: 
        is_prime=True #start prime as true to be disproven
        for dividers in prime_list:
            if count % dividers == 0:
                is_prime=False #once it's disproven stop the loop
                break
        if is_prime:
            prime_list.append(count) #if it's prime add it to the prime ist
        count+=1
        #it can't be bigger than the square root so break at this point
        if count**.5 > prime_list[-1]: 
            break
    return prime_list

def factors(value):
    prime_list=prime_numbers_list(3000)
    prime_list.append(894119)
    answer_list=[]
    if value==1:
        return []
    for index in range(-1, -len(prime_list)-1, -1):
        while value % prime_list[index] == 0 and value >= prime_list[index]:
                answer_list.append(prime_list[index])
                value/=prime_list[index]
    new_list = answer_list.sort()
    #return prime_numbers_list[-1]
    return answer_list
            
        
