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
    letters = [chr(65 + i % 4) for i in range(number)]
    for letter in letters:
        yield letter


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

    numbers = []
    if number <= 48:
        numbers = [(i // 4) + 1 for i in range(number)]
    else:
        numbers = [(i // 4 + 1) for i in range(48)]
        numbers.extend([(i // 4 + 14) for i in range(number - 48)])
    letters = [chr(65 + (i % 4)) for i in range(number)]
    for i in range(number):
        yield str(numbers[i]) + letters[i]


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """
    seats = generate_seats(len(passengers))
    result = {}
    for passenger, seat in zip(passengers, seats):
        result[passenger] = seat
    return result


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    ticket_code_len = 12
    zero_fills = ticket_code_len - len(flight_id)
    for seat_number in seat_numbers:
        zeros = '0' * (zero_fills - len(seat_number))
        yield seat_number + flight_id + zeros
