
class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num

    def valid(self):
        number = self.card_num.replace(" ", "")

        if len(number) <= 1:
            return False

        if not number.isdigit():
            return False

        total = 0
        reverse = number[::-1]

        for i in range(len(reverse)):
            digit = int(reverse[i])

            if i % 2 == 1:
                digit = digit * 2

                if digit > 9:
                    digit = digit - 9

            total = total + digit

        return total % 10 == 0
