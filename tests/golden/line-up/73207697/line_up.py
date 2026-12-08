def line_up(name, number):
    number_ending = ""
    if (str(number)[-1] == "1" and not str(number)[-2:] == "11") or (str(number)[-1] == "2" and not str(number)[-2:] == "12") or (str(number)[-1] == "3" and not str(number)[-2:] == "13"):
        if str(number)[-1] == "1":
            number_ending = "st"
        elif str(number)[-1] == "2":
            number_ending = "nd"
        else:
            number_ending = "rd"
    else:
        number_ending = "th"
    return name + ", you are the " + str(number) + number_ending + " customer we serve today. Thank you!"