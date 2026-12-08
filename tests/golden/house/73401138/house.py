def recite(start_verse, end_verse):

    nouns = [
        "the horse and the hound and the horn",
        "the farmer sowing his corn",
        "the rooster that crowed in the morn",
        "the priest all shaven and shorn",
        "the man all tattered and torn",
        "the maiden all forlorn",
        "the cow with the crumpled horn",
        "the dog",
        "the cat",
        "the rat",
        "the malt",
        "the house that Jack built",
    ]

    verbs = [
        "belonged to",
        "kept",
        "woke",
        "married",
        "kissed",
        "milked",
        "tossed",
        "worried",
        "killed",
        "ate",
        "lay in",
    ]

    def write_verse(verse_num, nouns=nouns, verbs=verbs):
        verse = f"This is {nouns[-verse_num]} "
        for i in range(verse_num - 1):
            index = -verse_num + i + 1
            verse += f"that {verbs[index]} {nouns[index]} "

        return verse.strip() + "."

    verse_list = []

    for i in range(start_verse, end_verse + 1):
        verse_list.append(write_verse(i))

    return verse_list
