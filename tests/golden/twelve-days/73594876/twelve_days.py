ORDINALS = [
    "first",
    "second",
    "third",
    "fourth",
    "fifth",
    "sixth",
    "seventh",
    "eighth",
    "ninth",
    "tenth",
    "eleventh",
    "twelfth",
]

GIFTS = [
    "a Partridge in a Pear Tree",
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
    "twelve Drummers Drumming",
]


def recite(start_verse, end_verse):
    verses = []
    for day in range(start_verse, end_verse + 1):
        gifts = GIFTS[:day][::-1]
        if len(gifts) > 1:
            gifts[-1] = "and " + gifts[-1]
        verses.append(
            "On the {} day of Christmas my true love gave to me: {}".format(
                ORDINALS[day - 1], ", ".join(gifts) + "."
            )
        )
    return verses
