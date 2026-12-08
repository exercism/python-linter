"""Functions for calculating steps in exchanging currency.

Python numbers documentation: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex

Overview of exchanging currency when travelling: https://www.compareremit.com/money-transfer-tips/guide-to-exchanging-currency-for-overseas-travel/
"""



def exchange_money(budget, exchange_rate):
    return budget / exchange_rate
    """Calculate estimated value after exchange.

    Parameters:
        budget (float): The amount of money you are planning to exchange.
        exchange_rate (float): The unit value of the foreign currency.

    Returns:
        float: The exchanged value of the foreign currency you can receive.

    Examples:
        >>> exchange_money(127.5, 1.2)
        106.25

        >>> exchange_money(200, 1.10)
        181.82

    This function calculates and returns the (estimated) value of the exchanged currency.

    """

    pass


def get_change(budget, exchanging_value):
    return budget - exchanging_value

    get_change(200,85)
    """Calculate currency left after an exchange.

    Parameters:
        budget (float): The amount of money you own.
        exchanging_value (float): The amount of your money you want to exchange now.

    Returns:
        float: The amount left of your starting currency after the exchange

    Examples:
        >>> get_change(127.5, 120.0)
        7.5

        >>> get_change(300.75, 150.25)
        150.50

    This function calculates and returns the amount of money left over from the budget
    after an exchange.

    """

    pass


def get_value_of_bills(denomination, number_of_bills):
    return int(denomination * number_of_bills)

    get_value_of_bills(5,128)
    
    """Calculate the total value of currency at current denomination.

    Parameters:
        denomination (int): The value of a single unit (bill).
        number_of_bills (int): The total number of units (bills).

    Returns:
        int: Calculated value of the units (bills).

    Examples:
        >>> get_value_of_bills(5, 128)
        640

        >>> get_value_of_bills(15.13, 16)
        242

    This function calculates and returns the total value of the bills (excluding fractional amounts).

    """

    pass


def get_number_of_bills(amount, denomination):
    return int (amount / denomination)

    get_number_of_bills(127.5,5)
   


def get_leftover_of_bills(amount, denomination):
    return amount % denomination

    get_leftover_of_bills(128,5)
    
def exchangeable_value(budget, exchange_rate, spread, denomination):
    new_rate = exchange_rate * (1 + spread / 100)
    exchanged_amount = budget / new_rate
    return (exchanged_amount // denomination) * denomination

    exchangeable_value(129,29)
    
