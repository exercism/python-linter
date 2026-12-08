"""Recite the lyric of popular children's song"""
def recite(start, take=1):
    """
    Parameters:
        start(int): start of the verse
        take(int): the number of verse
        
    Returns:
        the lyric of the verse
    """
    
    numbers = [
        "no",
        "one",
        "two",
        "three",
        "four",
        "five",
        "six",
        "seven",
        "eight",
        "nine",
        "ten"
    ]

    lyric = []
    for index in range(start, start - take, -1):
        bottle = "bottle" if index == 1 else "bottles"
        next_bottle = "bottle" if index-1 == 1 else "bottles"

        lyric.append(f"{numbers[index].capitalize()} green {bottle} hanging on the wall,")
        lyric.append(f"{numbers[index].capitalize()} green {bottle} hanging on the wall,")
        lyric.append(f"And if one green bottle should accidentally fall,")
        lyric.append(f"There'll be {numbers[index - 1]} green {next_bottle} hanging on the wall.")

        if index != start - take + 1:
            lyric.append("")


    return lyric