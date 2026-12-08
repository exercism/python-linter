
def recite(start_verse, end_verse):
    days = [
        "first", "second", "third", "fourth",
        "fifth", "sixth", "seventh", "eighth",
        "ninth", "tenth", "eleventh", "twelfth"
    ]

    gifts = [
        "a Partridge in a Pear Tree.",
        "two Turtle Doves",
        "three French Hens",
        "four Calling Birds",
        "five Gold Rings",
        "six Geese-a-Laying",
        "seven Swans-a-Swimming",
        "eight Maids-a-Milking",
        "nine Ladies Dancing",
        "ten Lords-a-Leaping",
        "eleven Pipers Piping",
        "twelve Drummers Drumming"
    ]

    result = []

    for day in range(start_verse, end_verse + 1):
        verse = "On the " + days[day - 1]
        verse = verse + " day of Christmas my true love gave to me: "

        for gift in range(day - 1, -1, -1):
            if gift == 0 and day > 1:
                verse = verse + "and "
            verse = verse + gifts[gift]

            if gift > 0:
                verse = verse + ", "

        result.append(verse)

    return result

