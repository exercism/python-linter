from operator import mod
def convert(number):
    divisors = [3,5,7]
    results = ["Pling", "Plang","Plong"]
    result =""
    for index, divisor in enumerate(divisors):
        if (mod(number,divisor)==0):
            result += results[index]
    return result if len(result)else str(number)
