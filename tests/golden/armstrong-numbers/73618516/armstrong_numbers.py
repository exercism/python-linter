def is_armstrong_number(number):
   foo = str(number)
   power = len(foo)

   total = sum(int(foo) ** power for digit in foo)
   return total == number
