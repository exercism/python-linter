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

    seats = ['A', 'B', 'C', 'D' ]
    count = 0
    
    for num in range(number):
        yield seats[count]
        count += 1
        count %= 4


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
    row = 1
    for i in range(number):
            if i>0 and i%4==0:
                    row += 1
                    if row==13:
                        row += 1
            yield f"{row}{next(letters)}"


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    passenger_map = {}
    total_passengers = len(passengers)
    seats = generate_seats(total_passengers)
    for passenger in passengers:
            passenger_map[passenger] = next(seats)

    return passenger_map




def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    for seat in seat_numbers:
            length1, length2 = len(seat), len(flight_id)
            total_length = length1 + length2
            str3 = "0"*(12-total_length)

            yield ''.join([seat,flight_id,str3])




#indexed_seats = generate_seats(5)
#print(next(indexed_seats))
#print(next(indexed_seats))
#print(next(indexed_seats))
#print(next(indexed_seats))
#print(next(indexed_seats))
