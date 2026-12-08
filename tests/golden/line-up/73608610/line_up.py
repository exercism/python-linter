"""Customer line up."""

def line_up(name, number):
    """Produces a sentence from the given name and order number.
    Parameters:
        name (str): a customer name
        number (int): order number
    Returns:
        str: a sentence with the ordinal number
    """
    end = str(number)[-2:]
    nth = "th"

    if end != "11" and end != "12" and end != "13":
        if end[-1] == "1":
            nth = "st"
        elif end[-1] == "2":
            nth = "nd"
        elif end[-1] == "3":
            nth = "rd"

    return f"{name}, you are the {number}{nth} customer we serve today. Thank you!"
