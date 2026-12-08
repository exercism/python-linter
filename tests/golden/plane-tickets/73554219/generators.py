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
    Seat_letters = ["A" , "B" , "C" , "D"]
    for i in range(number):
        yield Seat_letters [i % 4]
    pass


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
    letters = ["A", "B", "C", "D"]
    count = 0
    row = 1
    while count < number:
        if row == 13: #skips row 13
            row += 1
            continue
        for letter in letters:
            if count >= number:
                break
            else:
                yield f"{row}{letter}"
                count += 1
        row += 1
                
        
            

    pass


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """
    seat_numbers = generate_seats(len(passengers))
    return {passenger : next(seat_numbers) for passenger in passengers}

    pass


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    code_length = 12
    flight_id_length = len(flight_id)
    for seat in seat_numbers:
        seat_length = len(seat)
        rest_of_characters = code_length - (seat_length + flight_id_length)
        yield f"{seat}{flight_id}{'0' * rest_of_characters}"
    pass
