"""
"""

def leap_year(year):
    """与えられたyearがうるう年かどうかを判定する。
    Parameter:
        year(int): 年
    Return:
        yearがうるう年かどうか。（True | False）
    """
    if year % 4 != 0:
        return False
    if year % 100 == 0 and year % 400 != 0:
        return False
    return True