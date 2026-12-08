unités = {0:"zero",
          1:"one",
          2:"two",
          3:"three",
          4:"four",
          5:"five",
          6:"six",
          7:"seven",
          8:"eight",
          9:"nine", 
         10:"ten",
         11:"eleven",
         12:"twelve",
         13:"thirteen",
         14:"fourteen",
         15:"fifteen",
         16:"sixteen",
         17:"seventeen",
         18:"eighteen",
         19:"nineteen"}

dizaines = {1:"ten",
            2:"twenty",
            3:"thirty",
            4:"forty",
            5:"fifty",
            6:"sixty",
            7:"seventy",
            8:"eighty",
            9:"ninety"}

SUFFIX = {
    1_000_000_000:"billion",
    1_000_000:"million",
    1000:"thousand",
    100:"hundred", 
}

def say(number):
    if not 0 <= number < 999999999999 or type(number) is not int:
        raise ValueError("input out of range")
    
    result = []

    for value, suffix in SUFFIX.items():
        if number >= value:
            result.append(say(number//value) + " " + suffix)
            number %= value

    subresult = []
    
    if number >= 20:
        subresult.append(dizaines[number//10])
        number %= 10
    if number:
        subresult.append(unités[number])
    if subresult:
        result.append("-".join(subresult))
    
    if not result:
        return "zero"
    
    return " ".join(result)