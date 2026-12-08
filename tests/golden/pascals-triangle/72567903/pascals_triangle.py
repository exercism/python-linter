import math, sys

"""this module generetes a recurivse array of a pascal triangle"""

def rows(row_count):
    """this function generetes a recurivse array of a pascal triangle"""
    match row_count:
        case _ if row_count < 0:
            raise ValueError("number of rows is negative")
        case 0:
            return []
        case 1:
            return [[1]]
        case _ if row_count >= sys.getrecursionlimit():
            row_count -= 1
        
    return rows(row_count-1) + [[math.comb(row_count-1,index) for index in range(row_count)]]