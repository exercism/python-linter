"""
The number to be checked is `4539 3195 0343 6467`.

The first step of the Luhn algorithm is to start at the end of the number and double every second digit, beginning with the second digit from the right and moving left.

```text
4539 3195 0343 6467
↑ ↑  ↑ ↑  ↑ ↑  ↑ ↑  (double these)
```

"""
class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num
        return None

        digits = self.card_num.replace(" ", "")
        if len(digits) <= 1 or not digits.isdigit():
            return False

        def luhn_value(index, char):
            digit = int(char) * (2 if index % 2 else 1)
            return digit - 9 if digit > 9 else digit

        return sum(luhn_value(i, c) for i, c in enumerate(reversed(digits))) % 10 == 0
