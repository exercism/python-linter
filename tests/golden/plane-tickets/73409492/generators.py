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
    for index in range(number):
        if index % 4 == 0:
            yield "A"
        elif index % 4 == 1:
            yield "B"
        elif index % 4 == 2:
            yield "C"
        elif index % 4 == 3:
            yield "D"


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
    seat_number = 1
    letters = generate_seat_letters(number)
    for index in range(number):
        if seat_number == 13: seat_number += 1
        yield f"{seat_number}{next(letters)}"
        if index % 4 == 3: seat_number+=1


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """
    result = {}
    seat_number = generate_seats(len(passengers))
    for passenger in passengers:
        result[passenger] = next(seat_number)
    return result


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    
    for number in seat_numbers:
        result = f"{number}{flight_id}"
        yield  result + ("0" * (12-len(result))) 
