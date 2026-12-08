lyrics = {1: "and a Partridge in a Pear Tree.", 2: "two Turtle Doves, ", 3: "three French Hens, ", 4: "four Calling Birds, ", 5: "five Gold Rings, ", 6: "six Geese-a-Laying, ", 7: "seven Swans-a-Swimming, ", 8: "eight Maids-a-Milking, ", 9: "nine Ladies Dancing, ", 10: "ten Lords-a-Leaping, ", 11: "eleven Pipers Piping, ", 12: "twelve Drummers Drumming, "}

days = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth", 11: "eleventh", 12: "twelfth"}

def recite(start_verse, end_verse):
    if start_verse == end_verse == 1:
        return [             "On the first day of Christmas my true love gave to me: "             "a Partridge in a Pear Tree."         ]
    final_list = []
    for key in range(start_verse, end_verse+1):
        temp = f"On the {days[key]} day of Christmas my true love gave to me: "
        #final_list.append(temp)
        for key_2 in reversed(range(1, key+1)):
            if key == 1 and key_2 == 1:
                temp += "a Partridge in a Pear Tree."
            #final_list.append(lyrics[key_2])
            else:
                temp += lyrics[key_2]
        final_list.append(temp)
    return final_list
        
    #pass
