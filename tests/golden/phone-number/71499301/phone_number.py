class PhoneNumber:
    def __init__(self, number):
        self.number = PhoneNumber.valid_number(number)
        self.area_code = self.number[:3]

    def pretty(self):
        return f'({self.area_code})-{self.number[3:6]}-{self.number[6:]}'

    def valid_number(phone_number):
        phone_number = phone_number.translate(str.maketrans('+()-.', '     ')).replace(' ', '')

        if len(phone_number) < 10:
            raise ValueError("must not be fewer than 10 digits")

        if len(phone_number) > 11:
            raise ValueError("must not be greater than 11 digits")

        if len(phone_number) == 11:
            if phone_number[0] == '1':
                phone_number = phone_number[1:]
            else:
                raise ValueError("11 digits must start with 1")
        if any(char in "@:!" for char in phone_number):
            raise ValueError("punctuations not permitted")

        if not all(char.isnumeric() for char in phone_number):
            raise ValueError("letters not permitted")

        if int(phone_number[0]) < 2:
            if int(phone_number[0]) == 1:
                raise ValueError("area code cannot start with one")
            else:
                raise ValueError("area code cannot start with zero")

        if int(phone_number[3]) < 2:
            if int(phone_number[3]) == 1:
                raise ValueError("exchange code cannot start with one")
            else:
                raise ValueError("exchange code cannot start with zero")

        return phone_number
