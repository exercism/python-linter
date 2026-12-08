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
    for i in range(1,number+1):
        if i%4 == 1:
            yield "A"
        elif i%4 == 2:
            yield "B"
        elif i%4 == 3:
            yield "C"
        elif i%4 == 0:
            yield "D"
        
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
    row = 1
    seats = generate_seat_letters(number)
    for i in range(1,number+1):
            if i%4 == 0:
                yield str(row)+str(next(seats))
                row += 1
                if row == 13:
                    row =14
            else:
                yield str(row)+str(next(seats))
        
            
    pass


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """
    passengers_seat = {}
    seats = generate_seats(len(passengers))
    for item in passengers:
        passengers_seat[item] = next(seats)

    return passengers_seat
    pass


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    for item in seat_numbers:
        yield (item + flight_id).ljust(12,'0')
    pass
