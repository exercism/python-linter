
class PhoneNumber:
    def __init__(self, number):

        # Check for letters
        if any(char.isalpha() for char in number):
            raise ValueError("letters not permitted")

        # Check for invalid punctuation
        if any(not char.isdigit() and char not in " +-()." for char in number):
            raise ValueError("punctuations not permitted")

        # Extract digits
        digits = "".join(char for char in number if char.isdigit())

        # Validate length
        if len(digits) < 10:
            raise ValueError("must not be fewer than 10 digits")

        if len(digits) > 11:
            raise ValueError("must not be greater than 11 digits")

        # Remove country code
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

        # Store number details
        self.number = digits
        self.area_code = digits[:3]
        self.exchange_code = digits[3:6]

    # Format phone number
    def pretty(self):
        return f"({self.area_code})-{self.exchange_code}-{self.number[6:]}"
