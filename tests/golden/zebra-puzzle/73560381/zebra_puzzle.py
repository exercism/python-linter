
from itertools import permutations


def drinks_water():
    return solve_puzzle()["water"]


def owns_zebra():
    return solve_puzzle()["zebra"]


def solve_puzzle():
    houses = range(5)

    for colors in permutations(houses):
        red, green, ivory, yellow, blue = colors

        if green != ivory + 1:
            continue

        for nationalities in permutations(houses):
            englishman, spaniard, ukrainian, norwegian, japanese = nationalities

            if englishman != red or norwegian != 0:
                continue

            if abs(norwegian - blue) != 1:
                continue

            for drinks in permutations(houses):
                coffee, tea, milk, orange_juice, water = drinks

                if coffee != green or tea != ukrainian or milk != 2:
                    continue

                for hobbies in permutations(houses):
                    dancing, painting, reading, football, chess = hobbies

                    if painting != yellow:
                        continue

                    if football != orange_juice or chess != japanese:
                        continue

                    for pets in permutations(houses):
                        dog, snails, fox, horse, zebra = pets

                        if dog != spaniard or snails != dancing:
                            continue

                        if abs(reading - fox) != 1:
                            continue

                        if abs(painting - horse) != 1:
                            continue

                        return {
                            "water": next(
                                name for name, position in zip(
                                    ["Englishman", "Spaniard", "Ukrainian",
                                     "Norwegian", "Japanese"],
                                    nationalities
                                ) if position == water
                            ),
                            "zebra": next(
                                name for name, position in zip(
                                    ["Englishman", "Spaniard", "Ukrainian",
                                     "Norwegian", "Japanese"],
                                    nationalities
                                ) if position == zebra
                            ),
                        }
