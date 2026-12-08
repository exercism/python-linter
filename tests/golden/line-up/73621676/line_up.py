def line_up(name, number):

    last_two = 0
    if(len(str(number)) > 2):
	    last_two = int(str(number)[-2:])
    num_to_text_dict = {
	    1: "st",
	    2: "nd",
	    3: "rd",
    }

    last_num = int(str(number)[-1])

    if(number in [11, 12, 13] or last_two in [11,12,13]):
	    num_to_text = "th"
    else:
	    num_to_text = num_to_text_dict.get(int(last_num), "th")


    return f"{name}, you are the {number}{num_to_text} customer we serve today. Thank you!"

print(line_up("John", 112))
