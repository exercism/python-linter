from itertools import permutations


def _solve():
    positions = range(5)
    orderings = list(permutations(positions))

    for red, green, ivory, yellow, blue in orderings:
        # Green house is immediately to the right of the ivory house
        if green != ivory + 1:
            continue

        for englishman, spaniard, ukrainian, norwegian, japanese in orderings:
            # The Norwegian lives in the first house (index 0)
            if norwegian != 0:
                continue
            # The Englishman lives in the red house
            if englishman != red:
                continue
            # The Norwegian lives next to the blue house
            if abs(norwegian - blue) != 1:
                continue

            for coffee, tea, milk, orange_juice, water in orderings:
                # The person in the green house drinks coffee
                if coffee != green:
                    continue
                # The Ukrainian drinks tea
                if tea != ukrainian:
                    continue
                # The person in the middle house drinks milk (index 2)
                if milk != 2:
                    continue

                for dog, snails, fox, horse, zebra in orderings:
                    # The Spaniard owns the dog
                    if spaniard != dog:
                        continue

                    for dancing, painter, reading, football, chess in orderings:
                        # The snail owner likes to go dancing
                        if snails != dancing:
                            continue
                        # The person in the yellow house is a painter
                        if yellow != painter:
                            continue
                        # The person who enjoys reading lives next to the person with the fox
                        if abs(reading - fox) != 1:
                            continue
                        # The painter's house is next to the house with the horse
                        if abs(painter - horse) != 1:
                            continue
                        # The person who plays football drinks orange juice
                        if football != orange_juice:
                            continue
                        # The Japanese person plays chess
                        if japanese != chess:
                            continue

                        residents = {
                            englishman: "Englishman",
                            spaniard: "Spaniard",
                            ukrainian: "Ukrainian",
                            norwegian: "Norwegian",
                            japanese: "Japanese",
                        }
                        return residents[water], residents[zebra]

    raise RuntimeError("No solution found")


_WATER_DRINKER, _ZEBRA_OWNER = _solve()


def drinks_water():
    return _WATER_DRINKER


def owns_zebra():
    return _ZEBRA_OWNER
    