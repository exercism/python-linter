"""阿姆斯特朗数判断"""
def is_armstrong_number(number):
    if not number >= 0 or type(number) != int:
        raise ValueError("number must > 0 and number in int")
    else:
        sum=0
        StrNumber = str(number)
        Number_len = len(StrNumber)
        for item in range(Number_len):
            sum += int(StrNumber[item]) ** Number_len
        return sum == number