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

    counter = 0
    try:
        while counter < number:
            if counter == number:
                 return
            for letter in seat_letters[0:number]:
                yield letter
            counter+=1
    except StopIteration:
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

    seat_numbers = list(range(1,13))
    seat_numbers.extend(list(range(14,32)))

    seats_map = [seat for seat in seat_numbers for _ in range(4)]


    letter_gen = generate_seat_letters(number)


    for seat in seats_map[0: number]:
            yield str(seat) + str(next(letter_gen))


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    passenger_dict = {}

    seat_generator = generate_seats(len(passengers))
    for passenger in range(len(passengers)):
          passenger_dict[passengers[passenger]] = next(seat_generator)

    return passenger_dict


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    for seat in range(len(seat_numbers)):
        yield seat_numbers[seat] + flight_id
