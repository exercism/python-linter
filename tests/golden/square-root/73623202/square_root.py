"""这个文件用于计算给定数字的平方根。"""

def square_root(number):
    if number == 1:
        return 1
    
    search = [i + 1 for i in range(number)]

    mid = len(search) // 2
    left = 0
    right = len(search) - 1

    while left <= right:
        squ = mid * mid
        if squ < number:
            left = mid + 1
        elif squ > number:
            right = mid - 1
        elif squ == number:
            return mid
        mid = (left + right) // 2

    return None