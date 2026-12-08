
from itertools import permutations


def solve_puzzle():
    houses = range(5)

    for colors in permutations(houses):
        red, green, ivory, yellow, blue = (
            colors[0], colors[1], colors[2], colors[3], colors[4]
        )

        # Green house is immediately right of ivory house.
        if green != ivory + 1:
            continue

        # Norwegian lives in the first house.
        # Norwegian lives next to the blue house.
        if blue != 1:
            continue

        for nationalities in permutations(houses):
            englishman, spaniard, ukrainian, norwegian, japanese = (
                nationalities[0], nationalities[1],
                nationalities[2], nationalities[3],
                nationalities[4]
            )

            if englishman != red or norwegian != 0:
                continue

            for drinks in permutations(houses):
                water, coffee, tea, milk, orange_juice = (
                    drinks[0], drinks[1], drinks[2],
                    drinks[3], drinks[4]
                )

                if coffee != green or tea != ukrainian or milk != 2:
                    continue

                for pets in permutations(houses):
                    dog, snails, fox, horse, zebra = pets

                    if dog != spaniard:
                        continue

                    for hobbies in permutations(houses):
                        dancing, painting, reading, football, chess = hobbies

                        if snails != dancing:
                            continue

                        if yellow != painting:
                            continue

                        if football != orange_juice:
                            continue

                        if japanese != chess:
                            continue

                        if not any(
                            abs(reading - fox) == 1
                            for _ in [0]
                        ):
                            continue

                        if abs(painting - horse) != 1:
                            continue

                        return {
                            "water": next(
                                nationality
                                for nationality, house in zip(
                                    ["Englishman", "Spaniard", "Ukrainian",
                                     "Norwegian", "Japanese"],
                                    nationalities
                                )
                                if house == water
                            ),
                            "zebra": next(
                                nationality
                                for nationality, house in zip(
                                    ["Englishman", "Spaniard", "Ukrainian",
                                     "Norwegian", "Japanese"],
                                    nationalities
                                )
                                if house == zebra
                            )
                        }


def drinks_water():
    return solve_puzzle()["water"]


def owns_zebra():
    return solve_puzzle()["zebra"]
