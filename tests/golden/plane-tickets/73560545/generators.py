"""Functions to automate Conda airlines ticketing system."""


def generate_seat_letters(number):
    """Generate a series of letters for airline seats.

    Parameters:
        number (int): Total number of seat letters to be generated.

    Returns:
        generator: A generator that yields seat letters.

    Note:
        Seat letters are generated from A to D.
        After D the sequence starts again with A.
        For example: A, B, C, D, A, B

    """

    lets = ["A","B","C","D"]
    m = 0;
    while m < number:
        yield lets[m % 4]
        m += 1


def generate_seats(number):
    """Generate a series of identifiers for airline seats.

    Parameters:
        number (int): The total number of seats to be generated.

    Returns:
        generator: A generator that yields seat numbers.

    Note:
        A seat number consists of the row number and the seat letter.
        There is no row 13, and each row has 4 seats.

        Seats should be sorted from low to high.
        For example: 3C, 3D, 4A, 4B

    """

    lets = ["A","B","C","D"]
    m = 0;
    while m < number:
        letter = lets[m % 4]
        row = str(m//4 + 1 + int((m//4 + 1) >= 13))
        yield "".join([row,letter])
        m += 1


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    poss_seats = generate_seats(len(passengers))
    return dict(zip(passengers, poss_seats))


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    m=0
    while m < len(seat_numbers):
        code = f"{seat_numbers[m]}{flight_id}"
        if len(code) < 12:
            pad = "0" * (12 - len(code))
            code = code + pad
        yield code
        m += 1
