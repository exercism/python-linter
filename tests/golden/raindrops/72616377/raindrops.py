"""Your task is to convert a number into its corresponding raindrop sounds."""
import operator , math
def convert(number):
    """
    is divisible by 3, add "Pling" to the result.
    is divisible by 5, add "Plang" to the result.
    is divisible by 7, add "Plong" to the result.
    is not divisible by 3, 5, or 7, the result should be the number as a string.
    """
    result = ""
    if operator.mod(number,3)==0:
        result +="Pling"
    if operator.mod(number,5)==0:
        result +="Plang"
    if operator.mod(number,7)==0:
        result +="Plong"
    if result =="":
        result = f"{number}"
    return result
