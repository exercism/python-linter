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
    seat_letters = ['A', 'B', 'C', 'D']
    for num in range(number):
        yield seat_letters[num % 4]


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
    current_row = 1
    seats = generate_seat_letters(number)
    for _ in range(number):
        # print(f"Number: {number}, Attempt #{num + 1}: Current row: {current_row}")
        seat_letter = next(seats)
        yield str(current_row) + seat_letter
        if seat_letter == 'D':
            if current_row == 12:
                current_row += 2
            else:
                current_row += 1

def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """
    seats = generate_seats(len(passengers))
    return {passenger: next(seats) for passenger in passengers}
      


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    max_len = 12
    for seat_number in seat_numbers:
        yield seat_number + flight_id + '0' * (max_len - len(seat_number) - len(flight_id))
        
                                               
