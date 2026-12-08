"""Armstrong number checker function"""


def is_armstrong_number(number):
    """Verify if a given number is an armstrong number.

    Parameters:
        number (int): The number to verify

    Returns:
        bool: If the number is an armstrong number,
        either True or False.

    Function to check if a given number is an armstrong number.
    The number given must be an int, and will tell if the answer
    is either True or False.
    """

    if isinstance(number, int) is False:
        raise TypeError("Must input a number")
    elif number < 10:
        print(f"{number} is an armstrong number")
        return True
    else:
        number_list = list(map(int, str(number)))
        stockpile = 0
        result = 0
        for digit in number_list:
            try:
                print(f"digit:{digit}")
                stockpile = 0
                stockpile += digit ** len(str(number))
                result += stockpile
                print(f"test_rslt:{digit ** len(str(number))}")
            except TypeError as errormessage:
                print(errormessage)
                return False
        if result != number:
            print(f"{number} is not an armstrong number")
            return False
        else:
            print(f"{number} is an armstrong number")
            return True


def main():
    print(is_armstrong_number(153))


main()
