from itertools import permutations


def _solve():
    houses = [0, 1, 2, 3, 4]

    for red, green, ivory, yellow, blue in permutations(houses):
        if green != ivory + 1:
            continue
        if blue != 1:
            continue

        for englishman, spaniard, ukrainian, norwegian, japanese in permutations(houses):
            if norwegian != 0:
                continue
            if englishman != red:
                continue
            if abs(norwegian - blue) != 1:
                continue

            for coffee, tea, milk, orange_juice, water in permutations(houses):
                if coffee != green:
                    continue
                if ukrainian != tea:
                    continue
                if milk != 2:
                    continue

                for dancing, painter, reading, football, chess in permutations(houses):
                    if yellow != painter:
                        continue
                    if football != orange_juice:
                        continue
                    if japanese != chess:
                        continue

                    for dog, snail, fox, horse, zebra in permutations(houses):
                        if spaniard != dog:
                            continue
                        if snail != dancing:
                            continue
                        if abs(reading - fox) != 1:
                            continue
                        if abs(painter - horse) != 1:
                            continue

                        by_house = {
                            "Englishman": englishman,
                            "Spaniard": spaniard,
                            "Ukrainian": ukrainian,
                            "Norwegian": norwegian,
                            "Japanese": japanese,
                        }
                        water_drinker = next(
                            name for name, pos in by_house.items() if pos == water
                        )
                        zebra_owner = next(
                            name for name, pos in by_house.items() if pos == zebra
                        )
                        return water_drinker, zebra_owner

    raise RuntimeError("No solution found")


def drinks_water() -> str:
    return _solve()[0]


def owns_zebra() -> str:
    return _solve()[1]