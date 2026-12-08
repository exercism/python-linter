from math import sqrt
def primes(limit):

    number_list = list(range(2,limit+1))
    primes_list = []
    for number in number_list:
            if number == 2: primes_list.append(number)
            elif all(number % n != 0 for n in range(2,int(sqrt(number))+2)):
                primes_list.append(number)
            else:
                primes_list.append([number])

    output_list = [number for number in primes_list if type(number) == int]
    return output_list