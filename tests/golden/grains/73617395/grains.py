def square(number):
    finalList = []
    k = 1
    if number <= 0 or number >= 65:
        raise ValueError("square must be between 1 and 64")
    for i in range(number):
        coolNum = k
        k = k * 2
        finalList.append(coolNum)
        
    return finalList[number - 1]

def total():
    totalGrains = 0
    for num in range(1,65):
        totalGrains += square(num)

    return totalGrains
