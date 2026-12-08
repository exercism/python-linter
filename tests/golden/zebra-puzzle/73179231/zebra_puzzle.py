def drinks_water():
    pass


def owns_zebra():
    pass


from itertools import permutations

NATIONALITIES = ("Englishman", "Spaniard", "Ukrainian", "Norwegian", "Japanese")


def _solve():
    """Find the solution; return (water drinker, zebra owner)."""
    # Each variable is the house position (0-4, left to right) of that item.
    for red, green, ivory, yellow, blue in permutations(range(5)):
        if green != ivory + 1:                                   # 6
            continue
        for english, spaniard, ukrainian, norwegian, japanese in permutations(range(5)):
            if english != red or norwegian != 0:                 # 2, 10
                continue
            if abs(norwegian - blue) != 1:                       # 15
                continue
            for coffee, tea, milk, orange_juice, water in permutations(range(5)):
                if milk != 2 or coffee != green or ukrainian != tea:   # 9, 4, 5
                    continue
                for dancing, painting, reading, football, chess in permutations(range(5)):
                    if painting != yellow or football != orange_juice:  # 8, 13
                        continue
                    if japanese != chess:                               # 14
                        continue
                    for dog, snail, fox, horse, zebra in permutations(range(5)):
                        if spaniard != dog or snail != dancing:         # 3, 7
                            continue
                        if abs(reading - fox) != 1:                     # 11
                            continue
                        if abs(painting - horse) != 1:                  # 12
                            continue

                        by_house = {
                            english: "Englishman",
                            spaniard: "Spaniard",
                            ukrainian: "Ukrainian",
                            norwegian: "Norwegian",
                            japanese: "Japanese",
                        }
                        return by_house[water], by_house[zebra]


_SOLUTION = _solve()


def drinks_water():
    return _SOLUTION[0]


def owns_zebra():
    return _SOLUTION[1]