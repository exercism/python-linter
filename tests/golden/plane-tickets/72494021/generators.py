"""Functions to automate Conda airlines ticketing system."""
import math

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
    seat_dict = {0:'A',1:'B',2:'C',3:'D'}
    counter = 0
    while counter < number:
        yield seat_dict[counter%4]
        counter += 1
    return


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
    counter = 0
    while counter < number:
        row_value = math.floor(counter/4) + 1
        if row_value >= 13:
            row_value += 1
        yield str(row_value) + next(letters)
        counter += 1
    return
    


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    seats = generate_seats(len(passengers))
    passenger_dict = {}
    for passenger in passengers:
        passenger_dict[passenger] = next(seats)
    return passenger_dict


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    for seat in seat_numbers:
        temp_id = seat + flight_id
        zeroes_to_add = 12 - len(temp_id)
        ticket_id = temp_id + '0' * zeroes_to_add
        yield ticket_id
    return
