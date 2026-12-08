"""Let's sing a song."""

WORD = {
    0: "No",
    1: "One",
    2: "Two",
    3: "Three",
    4: "Four",
    5: "Five",
    6: "Six",
    7: "Seven",
    8: "Eight",
    9: "Nine",
    10: "Ten",
}

def recite(start, take=1):
    """Recites a song given the start and number of verses.
    Parameters:
        start (int): Where to begin
        take (int): How much to sing
    Returns:
        list[str]: Song lyrics from the given instruction."""

    if not (0 < start <= 10 and 0 < take <= start): return []
    
    song: list[str] = []
    num = start

    while take > 0:
        take -= 1

        num_begin = WORD[num];
        bottles_begin = "bottle" if num == 1 else "bottles"

        num -= 1
        num_remain = WORD[num].lower()
        bottles_remain = "bottle" if num == 1 else "bottles"

        song.extend([
            f"{num_begin} green {bottles_begin} hanging on the wall,",
            f"{num_begin} green {bottles_begin} hanging on the wall,",
            f"And if one green bottle should accidentally fall,",
            f"There'll be {num_remain} green {bottles_remain} hanging on the wall."
        ])
        if take > 0: song.append("")

    return song