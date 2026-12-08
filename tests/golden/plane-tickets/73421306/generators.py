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
    seats = 'ABCD'
    for index in range(number):
        yield seats[index % 4]
    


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
    letters = generate_seat_letters(number)
    for i in range(number):
        row = i // 4 + 1
        if row > 12:
            row += 1
        yield f'{row}{next(letters)}'
    


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """
    # assigned = {}
    seats = generate_seats(len(passengers))

    # for passenger in passengers:
    #     assigned[passenger] = next(seats)
    # return assigned
    return dict(zip(passengers, seats))


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    # for seat in seat_numbers:
    #     ticket = f'{seat}{flight_id}'
    #     num_of_zeros = 12 - len(ticket)
    #     ticket += '0' * num_of_zeros
    #     yield ticket
    for seat in seat_numbers:
        ticket = f'{seat}{flight_id}'
        yield ticket.ljust(12, '0')

# seats = generate_seats(100)
# for i in range(50):
#     print(next(seats))
# passengers = ['Jerimiah', 'Eric', 'Bethany', 'Byte', 'SqueekyBoots', 'Bob']
# print(assign_seats(passengers))
# seat_numbers = ['1A', '17D']
# flight_id = 'CO1234'
# ticket_ids = generate_codes(seat_numbers, flight_id)
# print(next(ticket_ids))
# print(next(ticket_ids))

