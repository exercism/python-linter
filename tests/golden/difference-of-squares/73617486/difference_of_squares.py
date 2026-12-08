def square_of_sum(number):
    totalSum = 0
    for i in range(1, number + 1):
        totalSum += i

    totalSum = (totalSum) ** 2
    return totalSum


def sum_of_squares(number):
    totalSquare = 0
    exp = 2
    for i in range(1, number + 1):
        totalSquare += (i ** exp) 
    return totalSquare
    
def difference_of_squares(number):
    return (square_of_sum(number) - sum_of_squares(number))