def recite(start_verse, end_verse):    
    days = ['first',
              'second',
              'third',
              'fourth',
              'fifth',
              'sixth',
              'seventh',
              'eighth',
              'ninth',
              'tenth',
              'eleventh',
              'twelfth']

    gifts = [
        'a Partridge in a Pear Tree',
        'two Turtle Doves',
        'three French Hens',
        'four Calling Birds',
        'five Gold Rings',
        'six Geese-a-Laying',
        'seven Swans-a-Swimming',
        'eight Maids-a-Milking',
        'nine Ladies Dancing',
        'ten Lords-a-Leaping',
        'eleven Pipers Piping',
        'twelve Drummers Drumming'
        
    ]

    verses = []

    for day in range(start_verse, end_verse + 1):
        verse_gifts = gifts[:day][::-1]

        if day > 1:
            verse_gifts[-1] = "and " + verse_gifts[-1]

        verse = (
            f"On the {days[day - 1]} day of Christmas "
            f"my true love gave to me: "
            f"{', '.join(verse_gifts)}."
        )

        verses.append(verse)

    return verses
    
