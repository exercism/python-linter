
"""Module for cleaning and validating North American phone numbers."""

import re


class PhoneNumber:
    """Clean and validate North American phone numbers."""

    def __init__(self, number):
        """Initialize and validate a phone number."""

        if re.search(r"[a-zA-Z]", number):
            raise ValueError("letters not permitted")

        if re.search(r"[^\d\s().+-]", number):
            raise ValueError("punctuations not permitted")

        digits = ""

        for character in number:
            if character.isdigit():
                digits = digits + character

        if len(digits) < 10:
            raise ValueError("must not be fewer than 10 digits")

        if len(digits) > 11:
            raise ValueError("must not be greater than 11 digits")

        if len(digits) == 11:
            if digits[0] != "1":
                raise ValueError("11 digits must start with 1")
            digits = digits[1:]

        if digits[0] == "0":
            raise ValueError("area code cannot start with zero")

        if digits[0] == "1":
            raise ValueError("area code cannot start with one")

        if digits[3] == "0":
            raise ValueError("exchange code cannot start with zero")

        if digits[3] == "1":
            raise ValueError("exchange code cannot start with one")

        self.number = digits
        self.area_code = digits[:3]

    def pretty(self):
        """Return the phone number in formatted style."""

        return "({})-{}-{}".format(
            self.number[:3],
            self.number[3:6],
            self.number[6:]
        )
