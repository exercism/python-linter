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
    qu = ['A','B','C','D']
    for i in range(number):
        el = qu.pop(0)
        yield el
        qu.append(el)        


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
    rows = number // 4
    seats = [ str(i)+c for i in range(1, rows+1 if rows < 13 else rows+2) if i!=13 for c in "ABCD"]
    
    last_row_seats = number % 4
    
    for i in range(1,last_row_seats+1):
        seats.append(str(rows+1 if rows < 13 else rows + 2) + chr(ord('A') + i - 1))

    for seat in seats:
        yield seat


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """
    seat_gen = generate_seats(len(passengers))
    res = {}
    for passenger in passengers:
        res[passenger] = next(seat_gen)
    return res


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    
    for seat in seat_numbers:
        ticket_number = seat + str(flight_id)
        zeroes = 12 - len(ticket_number)
        yield ticket_number + '0'*zeroes



        
