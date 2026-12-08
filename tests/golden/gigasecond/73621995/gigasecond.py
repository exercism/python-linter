"""这个文件用于确定某个日期之后一吉秒的日期和时间。"""

import datetime

def add(moment):
    """这个函数传入一个具体日期时间，要求返回这个日期之后一吉秒的时间，其中一吉秒为十亿秒"""
    gigasecond‌ = datetime.timedelta(seconds = 1000000000)

    return moment + gigasecond‌