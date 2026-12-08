"""这个文件用于计算给定数字的平方根。"""

def square_root(number):
    if number < 0:
        return None
    if number ==0 or number == 1:
        return 1
    
    left = 1
    right = number

    while left <= right:
        mid = (left + right) // 2
        squ = mid * mid

        if squ == number:
            return mid
        if squ < number:
            left = mid + 1
        elif squ > number:
            right = mid - 1

    return None