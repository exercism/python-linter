
import re


class PhoneNumber:
    def __init__(self, number):
        self.number = self.clean_number(number)

        self.area_code = self.number[:3]

    def clean_number(self, number):
        # Check for letters
        if re.search(r"[a-zA-Z]", number):
            raise ValueError("letters not permitted")

        # Check for invalid punctuation
        if re.search(r"[^0-9+().\-\s]", number):
            raise ValueError("punctuations not permitted")

        # Remove formatting characters
        digits = re.sub(r"[^0-9]", "", number)

        # Check length
        if len(digits) < 10:
            raise ValueError("must not be fewer than 10 digits")

        if len(digits) > 11:
            raise ValueError("must not be greater than 11 digits")

        # Handle country code
        if len(digits) == 11:
            if digits[0] != "1":
                raise ValueError("11 digits must start with 1")
            digits = digits[1:]

        # Validate area code
        if digits[0] == "0":
            raise ValueError("area code cannot start with zero")

        if digits[0] == "1":
            raise ValueError("area code cannot start with one")

        # Validate exchange code
        if digits[3] == "0":
            raise ValueError("exchange code cannot start with zero")

        if digits[3] == "1":
            raise ValueError("exchange code cannot start with one")

        return digits

    def pretty(self):
        return f"({self.number[:3]})-{self.number[3:6]}-{self.number[6:]}"


# Example and test cases
number = PhoneNumber("2234567890")

print("Number:", number.number)
print("Area code:", number.area_code)
print("Pretty format:", number.pretty())

number2 = PhoneNumber("12234567890")
print("Pretty format with country code:", number2.pretty())
