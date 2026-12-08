"""Functions to automate Conda airlines ticketing system."""


LETTERS = ("A", "B", "C", "D")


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

    # My first idea that works:
    # counter = 0
    # while counter < number:
        # index = counter - (counter // len(LETTERS) * len(LETTERS))
        # yield LETTERS[index]
        # counter += 1

    for number in range(number):
        yield LETTERS[number % len(LETTERS)]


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

    # My first idea that works:
    # counter = 0
    # letter = generate_seat_letters(number)
    # while counter < number:
        # row = 1 + counter // len(LETTERS)
        # if row >= 13:
            # row += 1
        # yield f"{row}{next(letter)}"
        # counter += 1


    for index, letter in enumerate(generate_seat_letters(number)):
        row = 1 + index // len(LETTERS)
        if row >= 13:
            row += 1
        yield f"{row}{letter}"



def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    return dict(zip(passengers, generate_seats(len(passengers))))


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    for seat in seat_numbers:
        yield f"{seat}{flight_id}".ljust(12, "0")
