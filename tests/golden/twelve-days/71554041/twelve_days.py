def recite(start_verse, end_verse):
    day = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth']
    clauses = 'twelve Drummers Drumming, eleven Pipers Piping, ten Lords-a-Leaping, nine Ladies Dancing, eight Maids-a-Milking, seven Swans-a-Swimming, six Geese-a-Laying, five Gold Rings, four Calling Birds, three French Hens, two Turtle Doves, and a Partridge in a Pear Tree.'.split(", ")
    bars = []
    for verse in range(start_verse - 1, end_verse, 1):
        bar = bars.append(f'On the {day[verse]} day of Christmas my true love gave to me: {", ".join(clauses[-(verse +1):]).removeprefix("and ")}')
    return(bars)

