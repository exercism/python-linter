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

    
    letters = ["A","B","C","D"]

    i = 0
    while i < number:
        yield letters[i%4]
        i += 1
        


def generate_seats(number):
    letters = generate_seat_letters(number)
    row = 1

    for _ in range(number):
        if row == 13:
            row += 1

        letter = next(letters)
        yield f"{row}{letter}"

        if letter == "D":
            row += 1
        


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    x = len(passengers)
    y = generate_seats(x)
    result = {}
    for passenger in passengers:
        result[passenger] = next(y)
    return result


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    for seat_number in seat_numbers:
        x = seat_number + flight_id
        while len(x) < 12:
           x = x + '0'
        yield x
