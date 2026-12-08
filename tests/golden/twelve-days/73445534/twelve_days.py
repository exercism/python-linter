ordinals = [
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
    "twelfth"]

gifts = [
    "a Partridge in a Pear Tree.",
    "two Turtle Doves, ",
    "three French Hens, ",
    "four Calling Birds, ",
    "five Gold Rings, ",
    "six Geese-a-Laying, ",
    "seven Swans-a-Swimming, ",
    "eight Maids-a-Milking, ",
    "nine Ladies Dancing, ",
    "ten Lords-a-Leaping, ",
    "eleven Pipers Piping, ",
    "twelve Drummers Drumming, "
]

def recite(start_verse: int, end_verse: int) -> str:
    verse = lambda verse_number: (f"On the {ordinals[verse_number-1]} day of Christmas my true love gave to me: {''.join(gifts[(verse_number-1):0:-1])}{"and "*(verse_number != 1)}{gifts[0]}")
    return [verse(i) for i in list(range(start_verse, end_verse + 1))]