
from itertools import permutations


def solve_puzzle():
    houses = range(5)

    for colors in permutations(houses):
        red, green, ivory, yellow, blue = colors

        if green != ivory + 1:
            continue

        for nationalities in permutations(houses):
            englishman, spaniard, ukrainian, norwegian, japanese = nationalities

            if englishman != red:
                continue

            if norwegian != 0 or abs(norwegian - blue) != 1:
                continue

            for drinks in permutations(houses):
                coffee, tea, milk, orange_juice, water = drinks

                if coffee != green or tea != ukrainian or milk != 2:
                    continue

                for pets in permutations(houses):
                    dog, snail, fox, horse, zebra = pets

                    if dog != spaniard:
                        continue

                    for hobbies in permutations(houses):
                        dancing, painting, reading, football, chess = hobbies

                        if dancing != snail:
                            continue

                        if painting != yellow:
                            continue

                        if football != orange_juice:
                            continue

                        if chess != japanese:
                            continue

                        if abs(reading - fox) != 1:
                            continue

                        if abs(painting - horse) != 1:
                            continue

                        return nationalities, water, zebra

    raise ValueError("No solution found")


def drinks_water():
    nationalities, water, zebra = solve_puzzle()

    for nationality, position in zip(
        ("Englishman", "Spaniard", "Ukrainian", "Norwegian", "Japanese"),
        nationalities
    ):
        if position == water:
            return nationality


def owns_zebra():
    nationalities, water, zebra = solve_puzzle()

    for nationality, position in zip(
        ("Englishman", "Spaniard", "Ukrainian", "Norwegian", "Japanese"),
        nationalities
    ):
        if position == zebra:
            return nationality
