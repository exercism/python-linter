
class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num

    def valid(self):
        # Remove spaces
        number = self.card_num.replace(" ", "")

        # Check length and ensure all characters are digits
        if len(number) <= 1 or not number.isdigit():
            return False

        # Convert string into a list of integers
        digits = [int(digit) for digit in number]

        # Double every second digit from the right
        for i in range(len(digits) - 2, -1, -2):
            digits[i] *= 2

            if digits[i] > 9:
                digits[i] -= 9

        # Check whether sum is divisible by 10
        return sum(digits) % 10 == 0
